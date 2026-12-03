import json
import re
from pathlib import Path

PRESETS = json.loads((Path(__file__).parent / "js" / "presets.json").read_text(encoding="utf-8"))
CUSTOM = "กำหนดเอง"
BEGIN = "Voice delivery directions (not spoken):"
END = "End of voice delivery directions."
BLOCK = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n*", re.S)
SECTION = re.compile(r"(?m)^detailed_description:[ \t]*\r?$")
SHOT = re.compile(r"(?m)^\[Shot\s+1\b[^\n]*")


def compose(prompt, channels):
    clean = BLOCK.sub("", prompt)
    lines = []
    notes = []
    speakers = set()
    for slot, channel in enumerate(channels, 1):
        if not channel["enabled"]:
            continue
        speaker = channel["speaker"].strip()
        if not speaker:
            notes.append(f"Audio slot {slot}: ไม่เพิ่มโทน เพราะยังไม่ได้ระบุผู้พูด")
            continue
        preset = channel["preset"]
        tone = channel["custom"].strip() if preset == CUSTOM else PRESETS.get(preset, "")
        if not tone:
            notes.append(f"Audio slot {slot}: ไม่เพิ่มโทน เพราะคำกำกับว่างหรือไม่มีพรีเซ็ตนี้")
            continue
        reference = f"<Audio {int(channel['reference'])}>"
        if reference not in clean:
            notes.append(f"Audio slot {slot}: {reference} ยังไม่ถูกกล่าวถึงในบทหลัก — ตรวจไฟล์และหมายเลขเสียง")
        if speaker in speakers:
            notes.append(f"Audio slot {slot}: ผู้พูด {speaker} ซ้ำกับช่องอื่น — ตรวจการผูกเสียง")
        speakers.add(speaker)
        lines.append(f"For {speaker}, using {reference} as the voice-timbre reference: {tone}")

    if not lines:
        return clean, "", "\n".join(notes) or "ปิดการกำกับโทนทั้งสามช่อง — ใช้ Prompt เดิม"

    directions = BEGIN + "\n" + "\n".join(lines) + "\n" + END
    section = SECTION.search(clean)
    if not section:
        return clean, directions, "ไม่ได้เพิ่มคำกำกับ: ไม่พบ detailed_description: ใน Prompt\n" + "\n".join(notes)

    # Stay inside detailed_description even when a draft has no shot marker yet.
    next_section = re.search(r"(?m)^(?:overall_soundscape|non_diegetic_music):", clean[section.end():])
    section_end = section.end() + next_section.start() if next_section else len(clean)
    shot = SHOT.search(clean, section.end(), section_end)
    at = shot.start() if shot else section.end()
    merged = clean[:at] + ("\n\n" if not shot else "") + directions + "\n\n" + clean[at:]
    report = "คำกำกับโทนที่เพิ่มจริง (ไม่ใช่บทพูด):\n" + "\n".join(lines)
    report += "\n\nเป็นคำชี้นำโมเดล ไม่ได้แก้ไฟล์เสียงหรือเปลี่ยนอารมณ์ของ Forced Audio"
    if notes:
        report += "\n\n" + "\n".join(notes)
    return merged, directions, report
