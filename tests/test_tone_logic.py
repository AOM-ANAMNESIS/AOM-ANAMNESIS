import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('tone_logic', ROOT / 'tone_logic.py')
logic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(logic)

PROMPT = '''subject_definitions:
(S1) uses <Audio 1>.
detailed_description:
[Shot 1] (S1) says: <d>[Thai] สวัสดีครับ</d>
overall_soundscape:
Quiet room.
non_diegetic_music:
N/A'''

def channel(**kw):
    return dict(dict(enabled=True, speaker='(S1)', reference=1,
                     preset='ธรรมชาติ', custom=''), **kw)

class CompositionTests(unittest.TestCase):
    def test_directions_do_not_change_spoken_dialogue(self):
        merged, directions, _ = logic.compose(PROMPT, [channel()])
        self.assertIn('<d>[Thai] สวัสดีครับ</d>', merged)
        self.assertLess(merged.index(directions), merged.index('[Shot 1]'))
        self.assertEqual(merged.count(logic.BEGIN), 1)

    def test_second_run_replaces_old_delivery(self):
        merged, _, _ = logic.compose(PROMPT, [channel()])
        second, _, _ = logic.compose(merged, [channel(preset=logic.CUSTOM, custom='Speak softly.')])
        self.assertEqual(second.count(logic.BEGIN), 1)
        self.assertIn('Speak softly.', second)
        self.assertNotIn(logic.PRESETS['ธรรมชาติ'], second)

    def test_disabled_channels_strip_previous_block(self):
        merged, _, _ = logic.compose(PROMPT, [channel()])
        clean, directions, _ = logic.compose(merged, [channel(enabled=False)])
        self.assertNotIn(logic.BEGIN, clean)
        self.assertEqual(directions, '')
        self.assertIn('<d>[Thai] สวัสดีครับ</d>', clean)

    def test_missing_section_returns_input_and_report(self):
        plain = 'A person speaks naturally.'
        merged, directions, report = logic.compose(plain, [channel()])
        self.assertEqual(merged, plain)
        self.assertTrue(directions)
        self.assertIn('detailed_description:', report)

    def test_section_without_shot_stays_before_soundscape(self):
        plain = PROMPT.replace('[Shot 1] ', '')
        merged, directions, _ = logic.compose(plain, [channel()])
        self.assertGreater(merged.index(directions), merged.index('detailed_description:'))
        self.assertLess(merged.index(directions), merged.index('overall_soundscape:'))

    def test_missing_audio_reference_is_reported(self):
        _, directions, report = logic.compose(PROMPT, [channel(reference=2)])
        self.assertIn('<Audio 2>', directions)
        self.assertIn('<Audio 2>', report)

    def test_duplicate_speaker_is_reported(self):
        _, directions, report = logic.compose(PROMPT, [channel(), channel(reference=2)])
        self.assertIn('ซ้ำ', report)
        self.assertIn('<Audio 1>', directions)
        self.assertIn('<Audio 2>', directions)

    def test_incomplete_channel_does_not_insert(self):
        for c in [channel(speaker=''), channel(preset=logic.CUSTOM, custom='')]:
            with self.subTest(channel=c):
                merged, directions, report = logic.compose(PROMPT, [c])
                self.assertEqual(merged, PROMPT)
                self.assertEqual(directions, '')
                self.assertTrue(report)

if __name__ == '__main__':
    unittest.main()
