from comfy_api.latest import io, ui

from .tone_logic import CUSTOM, PRESETS, compose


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
        return io.Schema(
            node_id="Kukkai_H3VoiceTones", display_name="AOM ANAMNESIS — H3 Voice Tones",
            category="AOM ANAMNESIS/H3", inputs=inputs,
            outputs=[io.String.Output("prompt", display_name="Prompt รวมโทน"),
                     io.String.Output("directions", display_name="คำกำกับโทนเท่านั้น")],
            is_output_node=True,
            description="กำกับโทนแยกสามเสียงด้วยพรีเซ็ตหรือข้อความเอง; ปิดแล้วไม่เพิ่มคำกำกับ ไม่แก้ไฟล์เสียงและไม่รับประกันผลการแสดงอารมณ์",
        )

    @classmethod
    def execute(cls, prompt, audio_1_enabled=False, audio_1_speaker="(S1)", audio_1_reference=1,
                audio_1_preset="ธรรมชาติ", audio_1_custom="", audio_2_enabled=False,
                audio_2_speaker="(S2)", audio_2_reference=2, audio_2_preset="ธรรมชาติ", audio_2_custom="",
                audio_3_enabled=False, audio_3_speaker="(S3)", audio_3_reference=3,
                audio_3_preset="ธรรมชาติ", audio_3_custom=""):
        channels = [
            dict(enabled=audio_1_enabled, speaker=audio_1_speaker, reference=audio_1_reference, preset=audio_1_preset, custom=audio_1_custom),
            dict(enabled=audio_2_enabled, speaker=audio_2_speaker, reference=audio_2_reference, preset=audio_2_preset, custom=audio_2_custom),
            dict(enabled=audio_3_enabled, speaker=audio_3_speaker, reference=audio_3_reference, preset=audio_3_preset, custom=audio_3_custom),
        ]
        merged, directions, report = compose(prompt, channels)
        return io.NodeOutput(merged, directions, ui=ui.PreviewText(report))
