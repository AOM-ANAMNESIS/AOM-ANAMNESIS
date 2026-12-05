"""Load a video produced upstream in the same ComfyUI execution."""
import os
from datetime import datetime
import folder_paths
from comfy_api.latest import ComfyExtension, InputImpl, Types, io, ui


class AOMLoadGeneratedVideo(io.ComfyNode):
    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="AOM_LoadGeneratedVideo",
            display_name="Load Generated Video (after save)",
            category="AOM/video",
            inputs=[io.String.Input("file", force_input=True)],
            outputs=[io.Video.Output()],
        )

    @classmethod
    def execute(cls, file):
        # The filename is an upstream result, unavailable during prompt validation.
        # Resolve and check it only after that upstream save has executed.
        if not isinstance(file, str) or not file.strip():
            raise ValueError("The upstream video saver did not return a filename")
        path = folder_paths.get_annotated_filepath(file)
        if not os.path.isfile(path):
            raise FileNotFoundError(f"Generated video was not saved: {file}")
        return io.NodeOutput(InputImpl.VideoFromFile(path))


class AOMFinalVideo(io.ComfyNode):
    @classmethod
    def define_schema(cls):
        return io.Schema(
            node_id="AOM_FinalVideo",
            display_name="Final Video",
            category="AOM/video",
            is_output_node=True,
            inputs=[
                io.Video.Input("video"),
                io.Boolean.Input("save_output", default=True),
                io.String.Input("filename_prefix", default="SeedHunter26"),
                io.Int.Input("crf", default=12, min=0, max=51),
            ],
            hidden=[io.Hidden.prompt, io.Hidden.extra_pnginfo],
            outputs=[io.Video.Output()],
        )

    @classmethod
    def execute(cls, video, save_output=True, filename_prefix="SeedHunter26", crf=12):
        base = folder_paths.get_output_directory() if save_output else folder_paths.get_temp_directory()
        width, height = video.get_dimensions()
        # Preserve the original workflow's date token without adding a second one.
        token = "%date:yyyyMMdd_hhmmss%"
        prefix = filename_prefix.replace(token, datetime.now().strftime("%Y%m%d_%H%M%S"))
        folder, filename, counter, subfolder, _ = folder_paths.get_save_image_path(prefix, base, width, height)
        name = f"{filename}_{counter:05}_.mp4"
        metadata = {}
        if cls.hidden is not None and cls.hidden.extra_pnginfo:
            metadata.update(cls.hidden.extra_pnginfo)
        if cls.hidden is not None and cls.hidden.prompt:
            metadata["prompt"] = cls.hidden.prompt
        # Kandinsky already returns an encoded file: preserve its encoded streams.
        # Original image components are encoded once at the user's original CRF.
        encoded = isinstance(video, InputImpl.VideoFromFile)
        video.save_to(
            os.path.join(folder, name),
            format=Types.VideoContainer("mp4"),
            codec=Types.VideoCodec("auto" if encoded else "h264"),
            metadata=metadata or None,
            crf=None if encoded else crf,
        )
        folder_type = io.FolderType.output if save_output else io.FolderType.temp
        return io.NodeOutput(video, ui=ui.PreviewVideo([ui.SavedResult(name, subfolder, folder_type)]))


class AOMVideoBridge(ComfyExtension):
    async def get_node_list(self):
        return [AOMLoadGeneratedVideo, AOMFinalVideo]


async def comfy_entrypoint():
    return AOMVideoBridge()
