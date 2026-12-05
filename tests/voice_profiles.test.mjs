import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {profileText,previewChannels} from '../js/tone_ui.mjs';

const profiles=JSON.parse(fs.readFileSync(new URL('../js/voice_profiles.json',import.meta.url),'utf8'));
const presets=JSON.parse(fs.readFileSync(new URL('../js/presets.json',import.meta.url),'utf8'));

test('profile defaults add no directions',()=>assert.equal(profileText({},profiles),''));
test('spoken tags are excluded from profile preview',()=>assert.equal(profileText({character:'<d>bad</d>'},profiles),''));
test('profile preview retains speaker and reference mapping',()=>{
    const c={enabled:true,preset:'ธรรมชาติ',custom:'',speaker:'(S2)',reference:3,character:'Warm voice',texture:'นุ่มละมุน'};
    const text=previewChannels([c],presets,profiles);
    assert(text.includes('Warm voice'));
    assert(text.includes('Soft, smooth'));
    assert(text.includes('<Audio 3> → (S2)'));
    assert(!previewChannels([{...c,enabled:false}],presets,profiles).includes('Warm voice'));
});
