# AOM Video Bridge (optional)

These helpers belong to the Seed Hunter + Kandinsky video workflow, not the voice-directions node itself.

Copy this entire `AOM-Video-Bridge` folder into `ComfyUI/custom_nodes/`, restart ComfyUI, then refresh the browser. Do not install a second copy if these node IDs are already available.

- `AOM_LoadGeneratedVideo` accepts a filename from an upstream saver. It checks existence at execution time, after the save finishes, rather than during prompt validation.
- `AOM_FinalVideo` previews and saves a VIDEO. Original image components are encoded at the selected CRF; an already encoded video, such as Kandinsky output, is saved with automatic stream preservation. `save_output=false` writes the preview into ComfyUI's temporary folder.

Requires the same recent V3 ComfyUI API as ANAMNESIS VOICE and the standard ComfyUI video dependencies, including PyAV. No model weights are provided. The helpers do not themselves upscale or generate a video.

The filename input uses ComfyUI's annotated paths, such as `clip.mp4 [output]`. Normal ComfyUI path checks still apply.
