const {readFileSync}=require('node:fs');
const assert=require('node:assert/strict');
const html=readFileSync('index.template.html','utf8');
const source=html.slice(html.indexOf('const languageGlossary='),html.indexOf('const audio={'));
const {languageParts,languageMarkup,speechParts,pickSpeechVoice,expandSpeechQueue,wordSpans,sourceWord,speechStart}=new Function("const esc=s=>String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));"+source+';return {languageParts,languageMarkup,speechParts,pickSpeechVoice,expandSpeechQueue,wordSpans,sourceWord,speechStart};')();
const voices=[{lang:'en-US',voiceURI:'en'},{lang:'iw-IL',voiceURI:'he'},{lang:'el-GR',voiceURI:'el'}];
const text="The Seleucids opposed the Maccabim in Modi’in. Antiochus IV Epiphanes.";
assert.equal(languageParts(text).map(x=>x.text).join(''),text);
assert.equal(languageMarkup('Maccabim & Seleucid'),'<span lang="he-Latn">Maccabim</span> &amp; Seleucid');
assert.equal(languageMarkup('Modi’in'),'<span lang="he-Latn">Modi’in</span>');
assert.equal(languageMarkup('Antiochus'),'<span lang="grc-Latn">Antiochus</span>');
assert.equal(languageMarkup('Maccabean Torah'), 'Maccabean Torah');
assert.equal(languageMarkup('NotMaccabim'), 'NotMaccabim');
const prefs={voices,english:voices[0],native:true};
const parts=speechParts(text,prefs);
assert(parts.some(x=>x.text==='מַכַּבִּים'&&x.lang==='he-IL'));
assert(parts.some(x=>x.text==='Ἀντίοχος'&&x.lang==='el-GR'));
assert(parts.some(x=>x.text.includes('Seleucids')&&x.lang==='en-US'));
assert.equal(speechParts(text,{...prefs,native:false}).map(x=>x.text).join(''),text);
assert.equal(speechParts(text,{...prefs,voices:[]}).map(x=>x.text).join(''),text);
assert.equal(pickSpeechVoice('he-IL',voices).voiceURI,'he');
assert.equal(expandSpeechQueue([{id:'test',text:'Maccabim'}],prefs)[0].id,'test');
console.log('Language markup, native voice routing, and unchanged fallback text passed');

const mapped=expandSpeechQueue([{blockIndex:0,text:'The Maccabim won.'},{blockIndex:1,text:'Next paragraph.'}],prefs);
assert.equal(mapped[1].text,'מַכַּבִּים');
assert.deepEqual(sourceWord(mapped[1],0),{start:4,end:12});
assert.deepEqual(sourceWord(mapped[0],0),{start:0,end:3});
assert.deepEqual(sourceWord(mapped[2],1),{start:13,end:16});
assert.deepEqual(speechStart(mapped,0,5),{index:1,offset:0});
assert.deepEqual(speechStart(mapped,0,13),{index:2,offset:1});
assert.deepEqual(speechStart(mapped,1,5),{index:3,offset:5});
assert.deepEqual(wordSpans('A Modi’in test.'),[{start:0,end:1},{start:2,end:9},{start:10,end:14}]);
console.log('Word offsets, native-term mapping and mid-paragraph start passed');

const hebrew='מָסַרְתָּ גִּבּוֹרִים בְּיַד חַלָּשִׁים';
const greek='τέκνα, ἀνδρίζεσθε';
const original=expandSpeechQueue([
 {blockIndex:0,text:hebrew,lang:'he'},
 {blockIndex:1,text:'You delivered the mighty.',lang:'en'},
 {blockIndex:2,text:greek,lang:'grc'},
 {blockIndex:3,text:'מַאי חֲנוּכָּה?',lang:'arc'}
],{...prefs,native:false});
assert.equal(original[0].text,hebrew);
assert.equal(original[0].voiceURI,'he');
assert.equal(original[0].native,false);
assert.equal(original[0].originalLanguage,true);
assert.equal(original[1].text,'You delivered the mighty.');
assert.equal(original[2].text,greek);
assert.equal(original[2].voiceURI,'el');
assert.equal(original[3].lang,'iw-IL');
assert.equal(original[3].text,'מַאי חֲנוּכָּה?');
assert.equal(original[3].voiceURI,'he');
assert.equal(expandSpeechQueue([{text:'מַאי חֲנוּכָּה?',lang:'arc'}],{voices:[],native:false})[0].lang,'arc');
assert.deepEqual(sourceWord(original[0],0),{start:0,end:hebrew.indexOf(' ')});
const missing=expandSpeechQueue([{text:hebrew,lang:'he'}],{voices:[],native:false});
assert.equal(missing[0].lang,'he');
assert.equal(missing[0].text,hebrew);
assert.equal(missing[0].voiceURI,undefined);
console.log('Original quotations retain their language and word offsets, even without installed voices');

const artSource=html.slice(html.indexOf('function placeholderText('),html.indexOf("document.addEventListener('error',event=>"));
const {missingArt,rasterArt}=new Function('const esc=s=>String(s).replace(/[&"<>]/g,c=>({"&":"&amp;","\\\"":"&quot;","<":"&lt;",">":"&gt;"}[c]));const artworkCatalog={known:{alt:"Known art",caption:"A specific caption",height:320}};const availableArtwork=new Set(["known"]);'+artSource+';return {missingArt,rasterArt};')();
assert.match(missingArt('A flame & darkness'),/https:\/\/placehold\.co\/480x270/);
assert.match(missingArt('A flame & darkness'),/alt="A flame &amp; darkness"/);
assert.match(missingArt('Portrait',{portrait:true}),/480x600/);
assert.match(rasterArt('missing','Missing illustration'),/class="placeholder-image"/);
assert.match(rasterArt('known','Ignored'),/assets\/art\/known-480\.webp/);
assert.match(rasterArt('known','Ignored'),/480x320/);
console.log('Accessible image placeholders and original artwork fallback passed');

assert.match(rasterArt('known','Ignored'),/<figcaption>A specific caption<\/figcaption>/);
const catalog=JSON.parse(html.match(/const artworkCatalog=(\{.*?\});/s)[1]);
assert(Object.values(catalog).every(a=>a.caption && a.alt));
assert(!html.includes('Generated historical interpretation · not a reconstruction'));

assert.match(missingArt('A flame shines in darkness'),/text=A%20flame%20shines%20in%20darkness/);
assert.match(missingArt('A detailed illustration description',{caption:'The planned caption'}),/text=The%20planned%20caption/);
assert.match(missingArt('A detailed illustration description',{caption:'The planned caption'}),/alt="A detailed illustration description"/);
assert.match(missingArt('A long caption with enough words to wrap over multiple lines'),/%5Cn/);
assert(!html.includes('Illustration+pending'));
const planned=JSON.parse(html.match(/const plannedArtCaptions=(\{.*?\});/s)[1]);
const locale=JSON.parse(readFileSync('en.json','utf8'));
for(const ch of locale.chapters){if(!ch.direction.leadRaster)assert(planned[ch.id+':lead']);for(const j of Object.keys(ch.direction.shots)){if(!ch.direction.rasterShots?.[j])assert(planned[ch.id+':'+j]);}}
console.log('Every planned missing scene has a descriptive placeholder caption');
