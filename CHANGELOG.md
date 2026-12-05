# Changelog

## 0.2.0 — 2026-12-05

- Rename the displayed node and category to ANAMNESIS VOICE, preserving `Kukkai_H3VoiceTones` compatibility.
- Add per-speaker vocal character, pitch, texture, pace and accent controls.
- Preserve the original 15 serialized widget positions; append 15 optional controls.
- Keep speech text and reference numbering unchanged; reject prompt tags in the new free-text profile fields.
- Warn about shared voice references; retain reference identity and distinguish speaker directions.
- Add profile previews and regression tests. Gemma4 is not loaded or called.
- Document the full workflow's external dependencies and include optional AOM Video Bridge helpers.

## 0.1.0

- Initial AOM ANAMNESIS publication.
- Three independently controlled voice-direction slots and eight presets.
- Custom delivery text, explicit speaker/reference mapping, and composition warnings.
- Idempotent insertion inside the H3 `detailed_description:` section.
- Responsive panel, resize handle, and node collapse control.
- Retained the original serialized node ID for workflow compatibility.
