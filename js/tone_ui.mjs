export function needsCustom(enabled, preset) {
    return Boolean(enabled) && preset === "กำหนดเอง";
}

export function previewChannels(channels, presets) {
    const rows = [];
    for (let i = 0; i < channels.length; i++) {
        const c = channels[i];
        if (!c.enabled) {
            rows.push(`Audio ${i + 1}: ปิด — ใช้คำกำกับจากบทหลัก`);
            continue;
        }
        const tone = c.preset === "กำหนดเอง" ? c.custom.trim() : presets[c.preset];
        rows.push(`Audio ${i + 1} → <Audio ${c.reference}> → ${c.speaker}\n${tone || "ยังไม่มีคำกำกับโทน"}`);
    }
    return rows.join("\n\n") + "\n\nไม่แก้ไฟล์เสียง • ตรวจผู้พูดให้ตรงบท • Forced Audio ใช้อารมณ์จากไฟล์เดิม";
}
