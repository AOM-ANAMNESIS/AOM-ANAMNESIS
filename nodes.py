from comfy_api.latest import io, ui

from .tone_logic import CUSTOM, PRESETS, PROFILE_OPTIONS, REFERENCE_DEFAULT, compose


class KukkaiH3VoiceTones(io.ComfyNode):
    @classmethod
    def define_schema(cls):
        inputs = [io.String.Input("prompt", force_input=True, display_name="Prompt หลัก")]
        for slot in range(1, 4):
            prefix = f"audio_{slot}"
            inputs.extend([
                io.Boolean.Input(f"{prefix}_enabled", default=False, display_name=f"Audio {slot} — เปิดกำกับโทน"),
                io.String.Input(f"{prefix}_speaker", default=f"(S{slot})", display_name=f"Audio {slot} — ผู้พูด",
                                tooltip="ใช้ชื่อ/รหัสผู้พูดให้ตรงกับบท เช่น <Subject 1> (S1)"),
                io.Int.Input(f"{prefix}_reference", default=slot, min=1, max=6, display_name=f"Audio {slot} — หมายเลขใน Prompt",
                             tooltip="ปกติ 1/2/3; เมื่อมีเสียงจากวิดีโอร่วมด้วย เลข Audio ที่โมเดลได้รับอาจเลื่อน ต้องตรวจการผูกเสียง"),
                io.Combo.Input(f"{prefix}_preset", options=[*PRESETS, CUSTOM], default="ธรรมชาติ", display_name=f"Audio {slot} — โทน"),
                io.String.Input(f"{prefix}_custom", default="", multiline=True, dynamic_prompts=False,
                                display_name=f"Audio {slot} — พิมพ์โทนเอง", tooltip="ใช้เฉพาะเมื่อเลือก กำหนดเอง ไม่ใส่บทพูดในช่องนี้"),
            ])
        # Append new optional widgets after all 15 legacy widgets. This keeps
        # saved Audio 2/3 settings at their existing serialized indices.
        for slot in range(1, 4):
            prefix = f"audio_{slot}"
            inputs.append(io.String.Input(f"{prefix}_character", default="", optional=True,
                          multiline=True, dynamic_prompts=False, display_name=f"Audio {slot} — ลักษณะเสียง",
                          tooltip="คำบรรยายเสียงเท่านั้น เช่น เสียงผู้หญิงนุ่ม กังวานเล็กน้อย; ไม่ใส่บทพูด"))
            for key, label in (("pitch", "ระดับเสียง"), ("texture", "เนื้อเสียง"), ("pace", "จังหวะพูด")):
                inputs.append(io.Combo.Input(f"{prefix}_{key}", options=list(PROFILE_OPTIONS[key]),
                              default=REFERENCE_DEFAULT, optional=True, display_name=f"Audio {slot} — {label}"))
            inputs.append(io.String.Input(f"{prefix}_accent", default="", optional=True,
                          dynamic_prompts=False, display_name=f"Audio {slot} — สำเนียง / การออกเสียง"))
        return io.Schema(
            node_id="Kukkai_H3VoiceTones", display_name="ANAMNESIS VOICE — H3 Voice Tones",
            category="ANAMNESIS VOICE/H3", inputs=inputs,
            outputs=[io.String.Output("prompt", display_name="Prompt รวมโทน"),
                     io.String.Output("directions", display_name="คำกำกับโทนเท่านั้น")],
            is_output_node=True,
            description="กำกับโทนและลักษณะเสียงแยกสามผู้พูด ตามแนวทาง Ref2VA; ไม่โหลด Gemma ไม่แก้ไฟล์เสียง และไม่เปลี่ยน Forced Audio",
        )

    @classmethod
    def execute(cls, prompt, audio_1_enabled=False, audio_1_speaker="(S1)", audio_1_reference=1,
                audio_1_preset="ธรรมชาติ", audio_1_custom="", audio_2_enabled=False,
                audio_2_speaker="(S2)", audio_2_reference=2, audio_2_preset="ธรรมชาติ", audio_2_custom="",
                audio_3_enabled=False, audio_3_speaker="(S3)", audio_3_reference=3,
                audio_3_preset="ธรรมชาติ", audio_3_custom="",
                audio_1_character="", audio_1_pitch=REFERENCE_DEFAULT, audio_1_texture=REFERENCE_DEFAULT,
                audio_1_pace=REFERENCE_DEFAULT, audio_1_accent="",
                audio_2_character="", audio_2_pitch=REFERENCE_DEFAULT, audio_2_texture=REFERENCE_DEFAULT,
                audio_2_pace=REFERENCE_DEFAULT, audio_2_accent="",
                audio_3_character="", audio_3_pitch=REFERENCE_DEFAULT, audio_3_texture=REFERENCE_DEFAULT,
                audio_3_pace=REFERENCE_DEFAULT, audio_3_accent=""):
        channels = [
            dict(enabled=audio_1_enabled, speaker=audio_1_speaker, reference=audio_1_reference, preset=audio_1_preset, custom=audio_1_custom),
            dict(enabled=audio_2_enabled, speaker=audio_2_speaker, reference=audio_2_reference, preset=audio_2_preset, custom=audio_2_custom),
            dict(enabled=audio_3_enabled, speaker=audio_3_speaker, reference=audio_3_reference, preset=audio_3_preset, custom=audio_3_custom),
        ]
        profiles = [
            (audio_1_character, audio_1_pitch, audio_1_texture, audio_1_pace, audio_1_accent),
            (audio_2_character, audio_2_pitch, audio_2_texture, audio_2_pace, audio_2_accent),
            (audio_3_character, audio_3_pitch, audio_3_texture, audio_3_pace, audio_3_accent),
        ]
        for channel, profile in zip(channels, profiles):
            channel.update(zip(("character", "pitch", "texture", "pace", "accent"), profile))
        merged, directions, report = compose(prompt, channels)
        return io.NodeOutput(merged, directions, ui=ui.PreviewText(report))
