# Full workflow dependencies

Audited 2026-12-05 against the saved **FoxFurEssence - Kandinsky Save and Clear** workflow, including every nested subgraph.

**ANAMNESIS VOICE alone has no model weights or extra Python dependencies. The full video workflow needs the other packs below.**

This repository does not distribute the user's full workflow or personal reference media. Installing a workflow JSON does not automatically install its custom nodes, model files or voice recordings.

## Custom node packs in the complete workflow

Install the external packs using their own instructions or ComfyUI Manager. For a workflow that opens without missing node types, install the listed packs even if an optional feature is currently bypassed. Only enabled execution paths require their model files at run time, subject to each pack's validation behavior.

| Pack | Node types found in the graph |
| --- | --- |
| [Included optional helper](extras/AOM-Video-Bridge) | `AOM_FinalVideo`, `AOM_LoadGeneratedVideo` |
| [ComfyUI-Easy-Use](https://github.com/yolain/ComfyUI-Easy-Use) | `easy blocker`, `easy ifElse`, `easy seed` |
| [ComfyUI-Fantastic-MiniMaxH3-PromptBuilder](https://github.com/Adudeguyman/ComfyUI-Fantastic-MiniMaxH3-PromptBuilder) | `MiniMaxH3MediaLoader`, `MiniMaxH3ReferenceSplitter` |
| [ComfyUI-H3-AnimeCadence](https://github.com/tazmannner/ComfyUI-H3-AnimeCadence) | `AnimeCadence` |
| [ComfyUI-H3-Prompt-IDE](https://github.com/ethanfel/ComfyUI-H3-Prompt-IDE) | `H3PromptIDE`, `H3PromptReferenceInputs` |
| [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes) | `GetImageRangeFromBatch`, `GetImageSizeAndCount`, `INTConstant`, `ImageBatchMulti`, `ImageResizeKJv2`, `LazySwitchKJ`, `MiniMaxChunkFeedForward`, `MiniMaxLowVRAMAttention`, `ModelPreviewOverrideKJ`, `PreviewAnimation`, `SimpleCalculatorKJ`, `VRAM_Debug` |
| [ComfyUI-KandinskySR](https://github.com/PedroMarinhoDev/ComfyUI-KandinskySR) | `KandinskyVideoSRLoader`, `KandinskyVideoSRUpscale` |
| This repository (ANAMNESIS VOICE) | `Kukkai_H3VoiceTones` |
| [ComfyUI-MiniMaxH3Mod](https://github.com/Luisacaotica/ComfyUI-MiniMaxH3Mod) | `MiniMaxH3RefModApply`, `MiniMaxH3RefModsLoader` |
| [ComfyUI-Pixaroma](https://github.com/pixaroma/ComfyUI-Pixaroma) | `PixaromaGroupSwitch`, `PixaromaLabel`, `PixaromaLoraLoader`, `PixaromaSliders`, `PixaromaSwitch`, `PixaromaText` |
| [ComfyUI-VFI](https://github.com/GACLove/ComfyUI-VFI) | `RIFEInterpolation` |
| [ComfyUI-VideoHelperSuite](https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite) | `VHS_GetImageCount`, `VHS_LoadAudioUpload`, `VHS_SelectFilename`, `VHS_VideoCombine` |
| [cg-use-everywhere](https://github.com/chrisgoringe/cg-use-everywhere) | `Anything Everywhere` |
| [rgthree-comfy](https://github.com/rgthree/rgthree-comfy) | `Any Switch (rgthree)` |

`MarkdownNote` and `Note` are frontend notes, not missing third-party Python nodes. UUID-named node types in this workflow are embedded subgraphs, not additional models to download.

## Built into ComfyUI

Use a recent ComfyUI with MiniMax H3, V3 `comfy_api`, video/audio tools, `ResolutionSelector`, string/math nodes and `BlockSparseAttention`. The local implementation was exercised with ComfyUI 0.47.1; older versions may lack these core node types. Updating a custom pack cannot supply missing core APIs.

## Optional AOM Video Bridge

The full workflow also needs **`AOM_FinalVideo` and `AOM_LoadGeneratedVideo`**. They are included in `extras/AOM-Video-Bridge`.

Copy that folder separately to `ComfyUI/custom_nodes/AOM-Video-Bridge`, restart ComfyUI and refresh the browser. Installing only the repository root registers the voice node; it does not automatically register this nested helper pack.

## Models and reference assets

The node repository includes no weights. Select files actually installed on the destination computer, using the model publishers' licenses and instructions:

- H3 diffusion model, such as `minimax_h3_fused_refdelta_r1024_turbo8_mystic07_int8_convrot.safetensors`.
- H3 text encoder, such as `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`.
- H3 video VAE and audio VAE matching the chosen workflow; the current main path uses a FP16 video VAE and FP32 audio VAE.
- Only the additional LoRAs you enable. A strength recorded in a recipe note does not enable or install that LoRA.
- Original H3 latent-upscale model when using the Original upscale pass.
- Kandinsky Video SR DiT, KVAE and the x2/x4 latent-upscaler weights selected by the Kandinsky loader. See [the Kandinsky pack](https://github.com/PedroMarinhoDev/ComfyUI-KandinskySR).
- RIFE or reference-modification weights when enabling those optional paths.
- Your own images, audio and video references; relink missing assets after importing a shared graph.

## GPU acceleration

ANAMNESIS VOICE itself runs prompt composition on the CPU. It does not require Gemma4, Triton, an API key or a separate voice model.

Kandinsky's `fast` CUDA path requires compatible Triton and a supported NVIDIA GPU. Without it, the pack may fall back to a much slower plain-PyTorch path. The tested Windows environment used Python 3.12.10, PyTorch 2.14.1+cu130, Triton Windows 3.8.0.post29 and RTX 3090. **Do not install that version blindly on another PyTorch version**; follow the [Triton Windows compatibility table](https://github.com/triton-lang/triton-windows). Embedded Python may also need the matching Python `include` and `libs` files.

A renamed display title preserves the internal ID `Kukkai_H3VoiceTones`. Do not load both the old voice pack and ANAMNESIS VOICE at once, because they register that same node ID.
