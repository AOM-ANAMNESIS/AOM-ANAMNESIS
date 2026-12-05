import { app } from "../../scripts/app.js";
import { needsCustom, previewChannels, profileText } from "./tone_ui.mjs";

const presets = await (await fetch(new URL("./presets.json", import.meta.url))).json();
const profiles = await (await fetch(new URL("./voice_profiles.json", import.meta.url))).json();
const panels = new WeakMap();

function element(tag, text, parent) {
    const el = document.createElement(tag);
    if (text) el.textContent = text;
    if (parent) parent.appendChild(el);
    return el;
}

function setupPanel(node) {
    const get = (name) => node.widgets.find((w) => w.name === name);
    for (const w of node.widgets) {
        if (!w.name.startsWith("audio_")) continue;
        w.type = "hidden";
        w.computeSize = () => [0, -4];
        if (w.inputEl) w.inputEl.style.display = "none";
    }
    const root = element("div");
    root.className = "kukkai-h3-tone-panel";
    const style = element("style", null, root);
    style.textContent = `
.kukkai-h3-tone-panel{box-sizing:border-box;position:relative;width:calc(100% - 12px);height:calc(100% - 12px);min-width:0;min-height:0;background:#221c27;color:#f3eaf4;font:14px system-ui;padding:12px;border-radius:10px;overflow:auto;container-type:inline-size}
.kukkai-h3-tone-panel *{box-sizing:border-box}
.kukkai-h3-tone-panel .columns{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
@container(max-width:780px){.kukkai-h3-tone-panel .columns{grid-template-columns:1fr}}
.kukkai-h3-tone-panel .panel-tools{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;font-size:12px;color:#c7b6ce}
.kukkai-h3-tone-panel .panel-tools button{background:#45344e;color:#fff;border:1px solid #735679;border-radius:5px;padding:4px 10px;cursor:pointer}
.kukkai-h3-tone-panel .panel-tools .resize-grip{cursor:nwse-resize;touch-action:none;font-size:18px;line-height:1;padding:4px 10px}
.kukkai-h3-tone-panel .voice{background:#302637;border:1px solid #735679;border-radius:8px;padding:12px;min-width:0}
.kukkai-h3-tone-panel .heading{display:flex;justify-content:space-between;align-items:center;color:#ffd1ef;font-weight:650;font-size:16px;margin-bottom:8px}
.kukkai-h3-tone-panel label{display:block;color:#d8c9dd;font-size:13px;margin:7px 0 4px}
.kukkai-h3-tone-panel input[type=text],.kukkai-h3-tone-panel input[type=number],.kukkai-h3-tone-panel select,.kukkai-h3-tone-panel textarea{width:100%;background:#19161e;color:#fff;border:1px solid #68526f;border-radius:5px;padding:6px;font:14px system-ui}
.kukkai-h3-tone-panel input[type=checkbox]{accent-color:#ed99d0;width:18px;height:18px;cursor:pointer}
.kukkai-h3-tone-panel textarea{height:54px;resize:vertical}
.kukkai-h3-tone-panel .tone-preview{font:12px/1.4 system-ui;color:#d6cbdc;background:#211b27;padding:7px;margin-top:8px;height:65px;overflow:auto;white-space:pre-wrap;border-radius:5px}
.kukkai-h3-tone-panel details{font-size:12px;color:#c6b5cd;margin-top:7px}
.kukkai-h3-tone-panel details input{max-width:70px;margin-left:8px}
.kukkai-h3-tone-panel .footer{font-size:12px;color:#c7b6ce;margin-top:9px;white-space:pre-wrap}
.kukkai-h3-tone-panel .off{opacity:.65}
`;
    const tools = element("div", null, root); tools.className = "panel-tools";
    element("span", "ลากปุ่ม ⤡ เพื่อปรับขนาด", tools);
    const collapse = element("button", "ย่อโหนด", tools);
    collapse.type = "button";
    collapse.addEventListener("pointerdown", (e) => e.stopPropagation());
    collapse.addEventListener("click", (e) => {
        e.stopPropagation();
        node.collapse();
        node.setDirtyCanvas(true, true);
        app.graph?.change();
    });
    const grip = element("button", "⤡", tools);
    grip.type = "button";
    grip.className = "resize-grip";
    grip.title = "ลากเพื่อย่อหรือขยายโหนด";
    grip.setAttribute("aria-label", "ลากปรับขนาด ANAMNESIS VOICE");
    grip.addEventListener("pointerdown", (e) => {
        if (e.button !== 0) return;
        e.preventDefault();
        e.stopPropagation();
        const start = { x: e.clientX, y: e.clientY, size: [...node.size] };
        const scale = app.canvas?.ds?.scale || 1;
        grip.setPointerCapture(e.pointerId);
        const move = (ev) => {
            ev.stopPropagation();
            node.setSize([
                Math.max(340, start.size[0] + (ev.clientX - start.x) / scale),
                Math.max(200, start.size[1] + (ev.clientY - start.y) / scale),
            ]);
            node.setDirtyCanvas(true, true);
        };
        const finish = (ev) => {
            ev.stopPropagation();
            grip.removeEventListener("pointermove", move);
            grip.removeEventListener("pointerup", finish);
            grip.removeEventListener("pointercancel", finish);
            if (grip.hasPointerCapture(ev.pointerId)) grip.releasePointerCapture(ev.pointerId);
            app.graph?.change();
        };
        grip.addEventListener("pointermove", move);
        grip.addEventListener("pointerup", finish);
        grip.addEventListener("pointercancel", finish);
    });
    const columns = element("div", null, root);
    columns.className = "columns";
    const controls = [];
    for (let slot = 1; slot <= 3; slot++) {
        const prefix = `audio_${slot}`;
        const card = element("div", null, columns); card.className = "voice";
        const header = element("div", null, card); header.className = "heading";
        element("span", `Audio ${slot}`, header);
        const enabled = element("input", null, header); enabled.type = "checkbox";
        enabled.setAttribute("aria-label", `Audio ${slot} เปิดกำกับโทน`);
        element("label", "ผู้พูด (ให้ตรงกับบท)", card);
        const speaker = element("input", null, card); speaker.type = "text";
        speaker.setAttribute("aria-label", `Audio ${slot} ผู้พูด`);
        element("label", "โทนเสียง", card);
        const preset = element("select", null, card);
        preset.setAttribute("aria-label", `Audio ${slot} โทนเสียง`);
        for (const name of [...Object.keys(presets), "กำหนดเอง"]) {
            const option = element("option", name, preset); option.value = name;
        }
        const customBox = element("div", null, card);
        element("label", "พิมพ์เฉพาะน้ำเสียง ไม่ใส่บทพูด", customBox);
        const custom = element("textarea", null, customBox);
        custom.setAttribute("aria-label", `Audio ${slot} พิมพ์โทนเอง`);
        custom.placeholder = "เช่น หยอกคนสนิท พูดกระชับ ไม่ลากเสียง";
        const profileBox = element("details", null, card);
        element("summary", "ลักษณะเสียงให้ต่างกัน", profileBox);
        element("label", "ลักษณะเสียงประจำผู้พูด (ไม่ใช่บทพูด)", profileBox);
        const character = element("textarea", null, profileBox);
        character.placeholder = "เช่น เสียงนุ่ม กังวานเล็กน้อย ออกเสียงชัด";
        character.setAttribute("aria-label", `Audio ${slot} ลักษณะเสียง`);
        const profileFields = { character };
        for (const [key, label] of [["pitch", "ระดับเสียง"], ["texture", "เนื้อเสียง"], ["pace", "จังหวะพูด"]]) {
            element("label", label, profileBox);
            const select = element("select", null, profileBox);
            select.setAttribute("aria-label", `Audio ${slot} ${label}`);
            for (const name of Object.keys(profiles[key])) {
                const option = element("option", name, select); option.value = name;
            }
            profileFields[key] = select;
        }
        element("label", "สำเนียง / การออกเสียง", profileBox);
        const accent = element("input", null, profileBox); accent.type = "text";
        accent.placeholder = "เว้นว่างเพื่อใช้เสียงอ้างอิง เช่น ไทยกลางชัดเจน";
        accent.setAttribute("aria-label", `Audio ${slot} สำเนียง`);
        profileFields.accent = accent;
        const preview = element("div", null, card); preview.className = "tone-preview";
        preview.setAttribute("aria-label", `Audio ${slot} คำกำกับที่ใช้`);
        const details = element("details", null, card);
        element("summary", "หมายเลขเสียงที่โมเดลอ้างอิง", details);
        element("span", "<Audio N>", details);
        const reference = element("input", null, details); reference.type = "number";
        reference.min = 1; reference.max = 6;
        reference.setAttribute("aria-label", `Audio ${slot} หมายเลขอ้างอิง`);
        reference.title = "ปกติใช้ 1/2/3; ถ้ามีเสียงจากวิดีโอร่วมด้วยต้องตรวจเลขที่โมเดลได้รับ";
        const fields = { enabled, speaker, preset, custom, reference, ...profileFields };
        for (const [suffix, input] of Object.entries(fields)) {
            const widget = get(`${prefix}_${suffix}`);
            if (!widget) { input.disabled = true; continue; }
            const event = input.tagName === "TEXTAREA" || input.type === "text" ? "input" : "change";
            input.addEventListener(event, () => {
                widget.value = suffix === "enabled" ? input.checked : suffix === "reference" ? Number(input.value) : input.value;
                widget.callback?.(widget.value);
                refresh(node);
                app.graph?.change();
            });
            input.addEventListener("pointerdown", (e) => e.stopPropagation());
            input.addEventListener("keydown", (e) => { if (!e.ctrlKey && !e.metaKey) e.stopPropagation(); });
        }
        controls.push({ prefix, card, ...fields, customBox, preview });
    }
    const footer = element("div", null, root); footer.className = "footer";
    const widget = node.addDOMWidget("voice_tone_panel", "H3_TONE_PANEL", root, {
        serialize: false, hideOnZoom: false, getMinHeight: () => 120,
    });
    widget.serialize = false;
    // Let the DOM widget fill the available node body. A custom computeSize
    // makes LiteGraph treat it as fixed height and locks the current width.
    widget.computeLayoutSize = () => ({ minHeight: 120, minWidth: 320 });
    node.resizable = true;
    panels.set(node, { controls, footer });
    node.setSize([1200, 430]);
    refresh(node);
}

function refresh(node) {
    const panel = panels.get(node);
    if (!panel) return;
    const get = (name) => node.widgets.find((w) => w.name === name)?.value;
    const channels = [];
    for (const c of panel.controls) {
        const enabled = get(`${c.prefix}_enabled`);
        const preset = get(`${c.prefix}_preset`);
        c.enabled.checked = enabled;
        for (const suffix of ["speaker", "preset", "custom", "reference", "character", "pitch", "texture", "pace", "accent"]) {
            c[suffix].value = get(`${c.prefix}_${suffix}`) ?? (["pitch", "texture", "pace"].includes(suffix) ? "ตามเสียงอ้างอิง" : "");
        }
        c.customBox.style.display = needsCustom(enabled, preset) ? "" : "none";
        c.card.classList.toggle("off", !enabled);
        const tone = preset === "กำหนดเอง" ? c.custom.value.trim() : presets[preset];
        const channel = { enabled, preset, custom: c.custom.value, speaker: c.speaker.value, reference: c.reference.value };
        for (const key of ["character", "pitch", "texture", "pace", "accent"]) channel[key] = c[key].value;
        const profile = profileText(channel, profiles);
        c.preview.textContent = enabled ? [tone || "ยังไม่มีคำกำกับ", profile].filter(Boolean).join("\n") : "ปิด — ไม่เพิ่มคำกำกับโทน";
        channels.push(channel);
    }
    panel.footer.textContent = "เปิดเฉพาะเสียงที่ใช้ • เปิด ‘ลักษณะเสียงให้ต่างกัน’ เพื่อกำกับแต่ละคน • ไม่ใส่บทพูดในช่องลักษณะเสียง • ไม่เปลี่ยนไฟล์ Forced Audio";
    panel.footer.title = previewChannels(channels, presets, profiles);
    node.setDirtyCanvas(true, true);
}

app.registerExtension({
    name: "Kukkai.H3VoiceTones",
    async beforeRegisterNodeDef(nodeType, nodeData) {
        if (nodeData.name !== "Kukkai_H3VoiceTones") return;
        const created = nodeType.prototype.onNodeCreated;
        nodeType.prototype.onNodeCreated = function () {
            const result = created?.apply(this, arguments);
            setupPanel(this);
            return result;
        };
        const configured = nodeType.prototype.onConfigure;
        nodeType.prototype.onConfigure = function () {
            const result = configured?.apply(this, arguments);
            refresh(this);
            return result;
        };
        const executed = nodeType.prototype.onExecuted;
        nodeType.prototype.onExecuted = function (message) {
            const result = executed?.apply(this, arguments);
            if (message.text && panels.has(this)) panels.get(this).footer.textContent = message.text.join("\n");
            return result;
        };
    },
});
