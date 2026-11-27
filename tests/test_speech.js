const {readFileSync}=require('node:fs');
const assert=require('node:assert/strict');
const html=readFileSync('index.template.html','utf8');
const source=html.slice(html.indexOf('const pronunciationGuide='),html.indexOf('const audio={'));
const {speechParts,pickSpeechVoice,expandSpeechQueue}=new Function(source+';return {speechParts,pickSpeechVoice,expandSpeechQueue};')();
assert.deepEqual(speechParts('The Seleucids opposed the Maccabim.',true),[
{text:'The ',lang:'en-US'},{text:'suh loo sidz',lang:'en-US'},{text:' opposed the ',lang:'en-US'},{text:'מַכַּבִּים',lang:'he-IL'}]);
assert.deepEqual(speechParts('Maccabim',false),[{text:'mah kah beem',lang:'en-US'}]);
assert.deepEqual(speechParts('Maccabim',true,{Maccabim:'muh kah beem'}),[{text:'muh kah beem',lang:'en-US'}]);
const voices=[{lang:'en-US',voiceURI:'en',localService:true},{lang:'iw-IL',voiceURI:'he'}];
assert.equal(pickSpeechVoice('he-IL',voices).voiceURI,'he');
assert.equal(pickSpeechVoice('en-US',voices,'en').voiceURI,'en');
assert.equal(pickSpeechVoice('he-IL',[]),undefined);
assert.deepEqual(expandSpeechQueue([{id:'test',text:'Maccabim'}],{hebrew:voices[1],overrides:{}}),[{id:'test',text:'מַכַּבִּים',lang:'he-IL'}]);
console.log('Speech segmentation, voice selection and overrides passed');
