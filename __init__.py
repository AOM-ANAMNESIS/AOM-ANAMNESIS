from comfy_api.latest import ComfyExtension

from .nodes import KukkaiH3VoiceTones

WEB_DIRECTORY = "./js"
__version__ = "0.2.0"


class KukkaiH3VoiceExtension(ComfyExtension):
    async def get_node_list(self):
        return [KukkaiH3VoiceTones]


async def comfy_entrypoint():
    return KukkaiH3VoiceExtension()


__all__ = ["comfy_entrypoint", "WEB_DIRECTORY"]
