# Credits and provenance

## Original workflow

The larger video workflow customized for this project is based on **MiniMax H3 Seed Hunter v3** by **foxydits / FoxFurEssence Films**. Credit for the original workflow structure, preview/seed-hunting approach and original upscale path belongs to its creator. ANAMNESIS is a customization and extension of that workflow, not its original author.

These links are preserved from the source workflow's own credit note:

- [Original workflow and updates on CivitAI](https://civitai.red/models/2881362/minimax-h3-seed-hunter-latent-upscaler-seamless-video-continuation-speedups-ref-mods)
- [FoxFurEssence tutorials and films](https://www.youtube.com/@foxfuressence)
- [FoxFurEssence community and coaching](https://www.skool.com/ai-filmmaking-w-foxfuressence-7902)

The personal workflow itself is not distributed in this node repository.

## Prompt guidance and underlying platform

- [MiniMaxAI / MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) — the underlying audiovisual model and H3 prompt conventions.
- [Wuli-art / Gemma4-for-MiniMax-H3-Prompt-Extend](https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend) — reference and inspiration for organizing Ref2VA audiovisual and voice descriptions. ANAMNESIS VOICE uses manually composed prompt directions; it does not bundle, load or run these Gemma4 weights. This acknowledgement does not claim that the voice node is a fork of Wuli-art's model or code.
- [Comfy-Org / ComfyUI](https://github.com/Comfy-Org/ComfyUI) and its contributors — the host application, V3 node API and frontend extension facilities.

## Community node developers

The full workflow also depends on the following independent projects. Their implementations remain the work of their respective authors and contributors; integrating their nodes does not transfer authorship to ANAMNESIS.

- [rgthree / rgthree-comfy](https://github.com/rgthree/rgthree-comfy)
- [kijai / ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes)
- [Kosinkadink / ComfyUI-VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite)
- [GACLove / ComfyUI-VFI](https://github.com/GACLove/ComfyUI-VFI) and its upstream contributors
- [ethanfel / ComfyUI-H3-Prompt-IDE](https://github.com/ethanfel/ComfyUI-H3-Prompt-IDE)
- [chrisgoringe / cg-use-everywhere](https://github.com/chrisgoringe/cg-use-everywhere)
- [Luisacaotica / ComfyUI-MiniMaxH3Mod](https://github.com/Luisacaotica/ComfyUI-MiniMaxH3Mod)
- [Adudeguyman / ComfyUI-Fantastic-MiniMaxH3-PromptBuilder](https://github.com/Adudeguyman/ComfyUI-Fantastic-MiniMaxH3-PromptBuilder)
- [yolain / ComfyUI-Easy-Use](https://github.com/yolain/ComfyUI-Easy-Use)
- [pixaroma / ComfyUI-Pixaroma](https://github.com/pixaroma/ComfyUI-Pixaroma)
- [tazmannner / ComfyUI-H3-AnimeCadence](https://github.com/tazmannner/ComfyUI-H3-AnimeCadence)
- [PedroMarinhoDev / ComfyUI-KandinskySR](https://github.com/PedroMarinhoDev/ComfyUI-KandinskySR) and the underlying Kandinsky model creators

See [WORKFLOW_DEPENDENCIES.md](WORKFLOW_DEPENDENCIES.md) for how these packs are used.

## ANAMNESIS additions

This repository supplies the ANAMNESIS VOICE prompt-direction controls: Thai delivery presets, three speaker/reference slots, optional vocal-character controls, prompt-block composition, a resizable panel and compatibility handling. The optional AOM Video Bridge helpers support the customized save/load and Final Video routing. These additions sit on top of the credited H3/ComfyUI ecosystem and the original Seed Hunter workflow.

Third-party projects, model weights and source workflows retain their own licenses and notices. This credits page does not relicense them or imply endorsement by their authors.
