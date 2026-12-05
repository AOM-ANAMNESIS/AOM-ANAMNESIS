# ANAMNESIS VOICE

## Credits and original work

The full video workflow is adapted from **MiniMax H3 Seed Hunter v3 by foxydits / FoxFurEssence Films**. Credit for the original workflow and third-party nodes remains with their creators. ANAMNESIS adds voice-direction controls and customized video routing.

See [CREDITS.md](CREDITS.md) for the original workflow links, Wuli-art prompt-guidance inspiration, MiniMax/ComfyUI foundations and community node authors. Gemma4 is acknowledged as a reference; its model is not included or run by this node.

Thai-first MiniMax H3 voice-delivery prompt controls for ComfyUI.

โหนดกำกับโทนเสียง MiniMax H3 สำหรับ ComfyUI เลือกน้ำเสียงแยกได้ 3 ช่อง พร้อมพรีเซ็ตภาษาไทยและข้อความกำกับเอง

**This is a prompt-conditioning helper, not a standalone speech synthesizer.** It does not generate audio, load voice models, modify audio files, or replace a MiniMax H3 generation workflow.

**Version 0.2.0** — voice character, pitch, texture, pace and accent controls added for each speaker.

## Features

- Independent enable/disable controls for Audio 1, Audio 2, and Audio 3.
- Speaker labels and explicit `<Audio N>` reference mapping.
- Eight delivery presets plus custom directions.
- Per-speaker vocal character, relative pitch, texture, speaking pace and accent.
- New controls are optional and default to the reference voice; the original 15 widgets keep their saved order.
- Warns when different speakers share the same audio reference.
- Ref2VA-inspired direction formatting; **Gemma4 is not installed or run**.
- Inserts directions inside `detailed_description:` without adding them to spoken dialogue.
- Replaces its previous directions rather than duplicating them on repeated processing.
- Warns about missing reference mentions, duplicate speakers, and incomplete controls.
- Resizable panel using the **⤡** handle; responsive columns and a **ย่อโหนด** collapse button.
- Preserves the internal node ID `Kukkai_H3VoiceTones` for existing workflows.

## Full workflow dependencies

**Installing this voice node alone does not install everything used by the Seed Hunter + Kandinsky workflow.** See [WORKFLOW_DEPENDENCIES.md](WORKFLOW_DEPENDENCIES.md) for the audited node packs and model requirements.

The local `AOM_FinalVideo` and `AOM_LoadGeneratedVideo` helpers are included separately in [extras/AOM-Video-Bridge](extras/AOM-Video-Bridge). Copy that folder into `ComfyUI/custom_nodes` only when using the shared video workflow.

No personal workflow, reference images, voice recordings or model weights are included.

## Requirements

- A recent ComfyUI version with the V3 `comfy_api.latest` API.
- A MiniMax H3 workflow that accepts a STRING prompt.
- This pack needs no additional Python packages, API keys, downloaded models, or external services of its own.

The original node and panel were exercised locally with ComfyUI 0.47.1 and frontend 1.59.15. Prompt composition has automated tests. Generated audio quality and every third-party workflow combination have not been validated.

## Installation

From your ComfyUI `custom_nodes` directory:

```sh
git clone https://github.com/AOM-ANAMNESIS/AOM-ANAMNESIS.git
```

Restart ComfyUI, then refresh the browser. Search for **ANAMNESIS VOICE — H3 Voice Tones** under **ANAMNESIS VOICE/H3**.

If you installed the earlier `ComfyUI-Kukkai-H3-VoiceTones` folder, move that old folder out of `custom_nodes` before installing this pack. Both register the same compatibility ID and should not be loaded together. Keep a backup of the old folder and your workflow.

## Quick start

Connect:

```text
H3 prompt editor (STRING)
          ↓
ANAMNESIS VOICE — H3 Voice Tones
          ↓ Prompt รวมโทน (STRING)
MiniMax H3 generation node's prompt input
```

1. Write an H3 prompt containing the exact section heading `detailed_description:`.
2. Enable only the audio slots actually used in your scene.
3. Enter each speaker's label exactly as it appears in your prompt, for example `(S1)` or `<Subject 1>`.
4. Choose a preset, or select **กำหนดเอง** and enter delivery directions without the dialogue itself.
5. Open **ลักษณะเสียงให้ต่างกัน** to optionally set vocal character, relative pitch, texture, pace and accent. Leave these at their defaults to retain the reference delivery. These are prompt directions, not guaranteed voice transformations.
6. Confirm each `<Audio N>` number matches the order received by the generation model.
7. Use **Prompt รวมโทน** as the downstream prompt. **คำกำกับโทนเท่านั้น** contains only the inserted directions for inspection.

An input without `detailed_description:` is returned without inserted directions, and the node reports why. The directions-only output is still available for inspection or manual routing.

### Minimal example

```text
subject_definitions:
<Subject 1> is an adult Thai speaker (S1), using <Audio 1> as a voice-timbre reference.

summary:
[reference generation + audio reference] A close-up of one person speaking naturally.

retention_analysis:
<Audio 1>: reference - vocal timbre only; do not copy the original words.

detailed_description:
[Shot 1] (S1) smiles gently and says once: <d>[Thai] วันนี้อากาศดีจัง</d>

overall_soundscape:
Quiet room ambience, clear natural speech.

non_diegetic_music:
N/A
```

For this example, enable Audio 1, use speaker `(S1)`, reference number `1`, and choose **อบอุ่นสนิทสนม**. Leave Audio 2 and Audio 3 disabled.

## พรีเซ็ตและการใช้งานภาษาไทย

| พรีเซ็ต | แนวทางการแสดง |
| --- | --- |
| ธรรมชาติ | สนทนาทั่วไป ชัดเจน ไม่ฝืน |
| อบอุ่นสนิทสนม | อ่อนโยน คุ้นเคย เป็นกันเอง |
| ขี้เล่นหยอกล้อ | หยอกเบา ๆ มีรอยยิ้มในเสียง |
| สดใสตื่นเต้น | มีพลังและดีใจ โดยไม่ตะโกน |
| อ่อนโยนจริงใจ | เปิดเผยความรู้สึกแบบพอดี |
| เหงาครุ่นคิด | เหงาหรือคิดถึงแบบไม่เล่นใหญ่ |
| จริงจังมั่นใจ | สงบ มั่นคง ไม่เป็นเสียงผู้ประกาศ |
| ไม่พอใจแบบเก็บอาการ | ตึงเล็กน้อย แต่ไม่ก้าวร้าว |
| กำหนดเอง | เขียนเฉพาะวิธีพูด ไม่ใส่บทพูดซ้ำ |

- ลากปุ่ม **⤡** ที่แถบบนของแผงเพื่อปรับความกว้างและความสูง
- กด **ย่อโหนด** เพื่อเก็บเหลือแถบชื่อ แล้วกดวงกลมซ้ายของชื่อเพื่อขยายกลับ
- ปิดทุกช่องเพื่อไม่เพิ่มคำกำกับใหม่ และลบคำกำกับเดิมที่โหนดนี้เคยแทรก
- ถ้า workflow มีเครื่องมือสร้างเสียงแยก ต้องเชื่อมเอาต์พุตของโหนดนี้เข้าทาง prompt ของเครื่องมือนั้นด้วย การวางโหนดไว้เฉย ๆ ไม่ได้ควบคุมทุกแขนงของ workflow

## Important limitations

- Directions guide the downstream model; they cannot guarantee a particular vocal performance.
- **Forced Audio:** if your workflow locks an already recorded audio file into the latent, this node does not change that file's emotion, timing, words, or speaker identity. Edit or regenerate the source audio instead.
- The reference number is not a file loader. You must load the actual audio elsewhere and verify the reference order, including audio originating from videos.
- Speaker labels are prompt text, not automatic speaker detection.
- This pack includes no model weights, reference recordings, personal workflows, or private prompts.

## Development checks

Python tests use only the standard library and do not require a running ComfyUI:

```sh
python -m unittest discover -s tests -p "test_*.py" -v
node --test tests/tone_ui.test.mjs
```

## Compatibility

The repository and display name are **ANAMNESIS VOICE**. The Python class and serialized ID remain `KukkaiH3VoiceTones` / `Kukkai_H3VoiceTones` so previously saved workflows can resolve the node. A workflow with a custom node title may continue showing that title.

This is an independent community extension, not an official MiniMax or ComfyUI release.
