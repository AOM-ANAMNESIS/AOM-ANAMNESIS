import test from 'node:test';
import assert from 'node:assert/strict';
import {needsCustom, previewChannels} from '../js/tone_ui.mjs';

test('custom text is only shown for an enabled custom channel', () => {
    assert.equal(needsCustom(true, 'กำหนดเอง'), true);
    assert.equal(needsCustom(false, 'กำหนดเอง'), false);
    assert.equal(needsCustom(true, 'ธรรมชาติ'), false);
});

test('preview maps each speaker to its actual audio reference', () => {
    const result = previewChannels([
        {enabled:true, preset:'กำหนดเอง', custom:'Speak softly.', speaker:'(S1)', reference:3},
        {enabled:false},
    ], {});
    assert.match(result, /<Audio 3>/);
    assert.match(result, /\(S1\)/);
    assert.match(result, /Speak softly\./);
    assert.match(result, /Audio 2: ปิด/);
});
