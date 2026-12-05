import json
import re
from pathlib import Path

PRESETS = json.loads((Path(__file__).parent / "js" / "presets.json").read_text(encoding="utf-8"))
PROFILE_OPTIONS = json.loads((Path(__file__).parent / "js" / "voice_profiles.json").read_text(encoding="utf-8"))
REFERENCE_DEFAULT = "ตามเสียงอ้างอิง"
CUSTOM = "กำหนดเอง"
BEGIN = "Voice delivery directions (not spoken):"
END = "End of voice delivery directions."
BLOCK = re.compile(re.escape(BEGIN) + r".*?" + re.escape(END) + r"\n*", re.S)
SECTION = re.compile(r"(?m)^detailed_description:[ \t]*\r?$")
SHOT = re.compile(r"(?m)^\[Shot\s+1\b[^\n]*")
RESERVED = re.compile(r"</?d\b|<\|?|(?:subject_definitions|detailed_description|overall_soundscape|non_diegetic_music):", re.I)


def profile_description(channel):
    """Optional voice distinctions; default values preserve the legacy output."""
    pieces, warnings = [], []
    for key, label in (("character", "Vocal character"), ("accent", "Accent and articulation")):
        value = str(channel.get(key, "")).strip()
        if value:
            if RESERVED.search(value) or BEGIN in value or END in value:
                warnings.append(f"{key}: ไม่ใช้คำกำกับที่มีแท็กบทพูดหรือหัวข้อ Prompt")
            else:
                pieces.append(f"{label}: {value}")
    for key in ("pitch", "texture", "pace"):
        choice = channel.get(key, REFERENCE_DEFAULT)
        if choice not in PROFILE_OPTIONS[key]:
            warnings.append(f"{key}: ไม่มีตัวเลือกนี้ จึงใช้ลักษณะจากเสียงอ้างอิง")
        else:
            value = PROFILE_OPTIONS[key][choice]
            if value:
                pieces.append(value)
    return " ".join(pieces), warnings


def compose(prompt, channels):
    clean = BLOCK.sub("", prompt)
    lines = []
    notes = []
    speakers = set()
    references = {}
    profiled = False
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
        profile, profile_notes = profile_description(channel)
        notes.extend(f"Audio slot {slot}: {note}" for note in profile_notes)
        line = f"For {speaker}, using {reference} as the voice-timbre reference: {tone}"
        if profile:
            profiled = True
            line += (f" Voice distinction for {speaker}: {profile} "
                     "Preserve this speaker's reference vocal identity. These are delivery directions, not spoken words; "
                     "do not copy dialogue from the reference audio.")
        lines.append(line)
        if reference in references and references[reference] != speaker:
            notes.append(f"Audio slot {slot}: {reference} ใช้ร่วมกับผู้พูดอื่น — ถ้าต้องการคนละเสียงชัดเจนควรใช้ไฟล์อ้างอิงต่างกัน")
        references[reference] = speaker

    if not lines:
        return clean, "", "\n".join(notes) or "ปิดการกำกับโทนทั้งสามช่อง — ใช้ Prompt เดิม"

    if profiled and len(speakers) > 1:
        lines.append("Keep each speaker's assigned voice and delivery distinct across their turns; do not exchange or blend their voice references.")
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
