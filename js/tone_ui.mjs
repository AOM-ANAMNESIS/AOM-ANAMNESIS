export function needsCustom(enabled, preset) {
    return Boolean(enabled) && preset === "กำหนดเอง";
}

export function profileText(channel, profiles) {
    const pieces = [];
    const reserved = /<|(?:subject_definitions|detailed_description|overall_soundscape|non_diegetic_music):|Voice delivery directions \(not spoken\):|End of voice delivery directions\./i;
    for (const [key, label] of [["character", "Vocal character"], ["accent", "Accent and articulation"]]) {
        const value = String(channel[key] || "").trim();
        if (value && !reserved.test(value)) pieces.push(`${label}: ${value}`);
    }
    for (const key of ["pitch", "texture", "pace"]) {
        const value = profiles?.[key]?.[channel[key] || "ตามเสียงอ้างอิง"];
        if (value) pieces.push(value);
    }
    return pieces.join(" ");
}

export function previewChannels(channels, presets, profiles = {}) {
    const rows = [];
    for (let i = 0; i < channels.length; i++) {
        const c = channels[i];
        if (!c.enabled) {
            rows.push(`Audio ${i + 1}: ปิด — ใช้คำกำกับจากบทหลัก`);
            continue;
        }
        const tone = c.preset === "กำหนดเอง" ? c.custom.trim() : presets[c.preset];
        const profile = profileText(c, profiles);
        rows.push(`Audio ${i + 1} → <Audio ${c.reference}> → ${c.speaker}\n${tone || "ยังไม่มีคำกำกับโทน"}${profile ? `\n${profile}` : ""}`);
    }
    return rows.join("\n\n") + "\n\nไม่แก้ไฟล์เสียง • ตรวจผู้พูดให้ตรงบท • Forced Audio ใช้อารมณ์จากไฟล์เดิม";
}
