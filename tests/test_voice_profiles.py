import importlib.util
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('profile_logic',ROOT/'tone_logic.py')
logic=importlib.util.module_from_spec(spec)
spec.loader.exec_module(logic)
PROMPT='''subject_definitions:
<Audio 1> is the voice reference for (S1).
<Audio 3> is the voice reference for (S2).
detailed_description:
[Shot 1] (S1) says <d>[Thai] สวัสดีครับ</d> and (S2) says <d>[Thai] จริงเหรอ?</d>
overall_soundscape:
Quiet room.
non_diegetic_music:
N/A'''

def channel(**values):
    return dict(dict(enabled=True,speaker='(S1)',reference=1,preset='ธรรมชาติ',custom=''),**values)

class VoiceProfileTests(unittest.TestCase):
    def test_defaults_preserve_legacy_directions(self):
        default=channel(character='',accent='',pitch=logic.REFERENCE_DEFAULT,texture=logic.REFERENCE_DEFAULT,pace=logic.REFERENCE_DEFAULT)
        self.assertEqual(logic.compose(PROMPT,[channel()]),logic.compose(PROMPT,[default]))

    def test_profiles_do_not_change_dialogue_or_reference_numbers(self):
        channels=[channel(character='Bright voice',texture='ใสกระจ่าง'),channel(speaker='(S2)',reference=3,character='Warm voice',pitch='ต่ำลงเล็กน้อย')]
        merged,directions,_=logic.compose(PROMPT,channels)
        self.assertEqual(re.findall(r'<d>.*?</d>',merged),re.findall(r'<d>.*?</d>',PROMPT))
        self.assertIn('For (S1), using <Audio 1>',directions)
        self.assertIn('For (S2), using <Audio 3>',directions)
        self.assertIn('Bright voice',directions)
        self.assertIn('Warm voice',directions)

    def test_disable_removes_profile(self):
        merged,_,_=logic.compose(PROMPT,[channel(character='Bright voice')])
        clean,directions,_=logic.compose(merged,[channel(enabled=False)])
        self.assertNotIn('Bright voice',clean)
        self.assertEqual(directions,'')

    def test_spoken_tags_in_profiles_are_rejected(self):
        merged,directions,report=logic.compose(PROMPT,[channel(character='<d>[Thai] unwanted</d>')])
        self.assertNotIn('unwanted',merged)
        self.assertNotIn('<d>',directions)
        self.assertIn('character:',report)

    def test_shared_reference_warns(self):
        _,_,report=logic.compose(PROMPT,[channel(),channel(speaker='(S2)')])
        self.assertIn('ใช้ร่วมกับผู้พูดอื่น',report)

    def test_invalid_profile_choice_is_not_inserted(self):
        _,directions,report=logic.compose(PROMPT,[channel(pitch='invalid custom value')])
        self.assertNotIn('invalid custom value',directions)
        self.assertIn('pitch:',report)

if __name__=='__main__':
    unittest.main()
