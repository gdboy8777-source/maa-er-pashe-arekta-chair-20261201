# MAA-ER PASHE AREKTA CHAIR
## Ultra-Detailed 2D Storyboard & Direction Blueprint
### Bengal Lived-in Motion Storybook · Remotion Production

**Source script:** `Pasted text(2).txt`  
**Visual authority:** `Bengal_Lived_in_Motion_Storybook_Style_Bible.md`  
**Master frame:** 1920 × 1080 · 16:9 · 24 FPS  
**Production:** Original code-based 2D animation with Remotion (SVG/CSS/Canvas as appropriate)  
**Document type:** Storyboard, shot design, acting direction, camera blocking, set/prop continuity, audio-sync instructions

---

# 0. Production mandate

এই storyboard-টি **Bengal Lived-in Motion Storybook** style অনুযায়ী নতুন করে তৈরি। এর লক্ষ্য: সহজ, পরিষ্কার geometric character design; কিন্তু মুখ, চোখ, body acting ও interaction হবে expressive। Background হবে সত্যিকারের বসবাসযোগ্য বাংলাদেশি পরিবেশের মতো, controlled detail ও material texture-সহ। Camera movement থাকবে সংযত ও story-motivated।

**এটি Bulbul-এর কোনো shot, character, title card, colour treatment, rig, pose sequence বা exact visual signature-এর recreation নয়।** Desired quality-level হলো accessible Bengali story animation, কিন্তু character construction, palette application, composition, graphic language, props, animation paths ও scene treatment হবে আমাদের নিজস্ব।

## 0.1 Non-negotiable technical settings

| Setting | Locked value |
|---|---|
| Canvas | 1920 × 1080 |
| Aspect ratio | 16:9 |
| Export frame rate | 24 FPS |
| Remotion timebase | frame-based; integer frame boundaries |
| Art approach | original vector/shape-based 2D; code-authored assets |
| Camera space | 2D scene layers; controlled parallax only when motivated |
| Character style | simple geometric construction, distinctive silhouettes, expressive face/body |
| Background style | layered, culturally grounded, selective visible textures |
| Transitions | primarily motivated hard cuts, match cuts or restrained fades only when story supports them |
| Burned-in subtitles | none by default; separate SRT remains separate |
| Music/SFX | narration stays clearly foregrounded; SFX subtle and motivated |

## 0.2 AUDIO IS THE BOSS — timing authority

**এই storyboard-এ কোনো fabricated timestamp দেওয়া হয়নি।** এখনো final narration audio সরবরাহ করা হয়নি, তাই 00:00–00:xx timecode বা shot duration অনুমান করে lock করা হবে না। Agent যখন script + actual narration audio পাবে, তখন:

1. Audio waveform ও spoken-word transcript থেকে প্রতিটি narration anchor-এর প্রকৃত start/end time বের করবে। Script-এর paragraph length দেখে duration অনুমান করবে না।
2. নিচের প্রতিটি shot-এর **Audio anchor**-কে waveform-এ খুঁজে `audioStartSec`, `audioEndSec`, `startFrame`, `endFrame` নির্ধারণ করবে। `frame = round(audioTime × 24)`।
3. একই sentence-এর মধ্যে shot change হতে পারে, আবার emotion/action সম্পূর্ণ করার জন্য কয়েকটি sentence একই shot-এ থাকতে পারে। এই storyboard-এর panel count বাধ্যতামূলক cut count নয়। প্রয়োজন হলে adjacent panels merge বা split করা যাবে, তবে narrative order বদলানো যাবে না।
4. কোনো shot-এ visual আগে দেখিয়ে narration পরে বলা যাবে না। Narration কোনো object বা character introduce করার আগেই সেটি reveal করা যাবে না, যদি না এটি স্পষ্ট cold-open/foreshadowing হিসেবে নির্দেশিত থাকে।
5. Audio-তে pause, breath, hesitation, emotional break থাকলে সেগুলোকে অভিনয়ের সময় হিসেবে ব্যবহার করবে। কথার মাঝখানে জোর করে cut দেবে না।
6. TTS-এ কোনো line বাদ পড়লে, পুনরাবৃত্তি হলে, বা script থেকে pronunciation বদলে গেলে **audio-তে যা বলা হয়েছে সেটিই final sync source**। Storyboard-এর text cue দিয়ে audio-কে override করা যাবে না।
7. Narrator যদি সব চরিত্রের dialogue-ও এক কণ্ঠে পড়ে, তাহলে সেই কণ্ঠকে স্বয়ংক্রিয়ভাবে চরিত্রের মুখের voice ধরে lip-sync করবে না। সে ক্ষেত্রে quoted dialogue-এ character-এর acting, eyeline ও gesture থাকবে; mouth movement কেবল ন্যূনতম natural pose change, কিন্তু phoneme lip-sync নয়। আলাদা character voice/track থাকলে কেবল প্রকৃত speaker-কে lip-sync করবে।
8. Narration-only passage-এ কোনো character-কে অকারণে কথা বলার মতো mouth-flap করাবে না।
9. সব sound cue narration-এর নিচে থাকবে। Footstep, cup contact, phone vibration, rain, door, market ambience—শুধু visual action ঘটলে এবং mix-এ narration ঢেকে না দিলে ব্যবহার করবে।
10. Final render-এর পরে audio-র শুরু থেকে শেষ পর্যন্ত পুরোটা শুনে/দেখে shot order, dialogue bubble, lip-sync, prop action ও narration-এর semantic match যাচাই করবে।

### Audio anchor ID format

প্রতিটি panel-এর ID `S01`, `S02`…। Agent চাইলে timeline data-তে এভাবে সংরক্ষণ করবে:

```ts
type AudioMappedShot = {
  shotId: string;
  anchorText: string;        // exact phrase from the spoken script
  audioStartSec: number;     // derived from supplied audio
  audioEndSec: number;       // derived from supplied audio
  startFrame: number;        // round(audioStartSec * 24)
  endFrame: number;          // round(audioEndSec * 24)
  visualAction: string;
  speakerId?: string;        // only for actual character-voice audio
  lipSyncMode: 'none' | 'phoneme' | 'limited-mouth-shapes';
};
```

## 0.3 Screen-coordinate convention

সব position 1920×1080 canvas-এর pixel coordinate-এ দেওয়া।

- `x` = character/prop-এর horizontal centre।
- `feetY` = character-এর পায়ের contact baseline।
- `headTopY` = মাথার সর্বোচ্চ দৃশ্যমান বিন্দু; close-up-এ crop নির্দেশনা আলাদা।
- `WIDE`-এ প্রধান character সাধারণত 330–420 px tall; `MEDIUM`-এ আনুমানিক 480–620 px visible height; `CLOSE`-এ torso/head frame-এর বড় অংশ নেবে। Character rig-এর actual proportions অনুযায়ী সামান্য adjust করা যাবে।
- গুরুত্বপূর্ণ face/hand/object action title-safe-এর বাইরেও যেতে পারবে না; default safe margin 90 px।
- 2D perspective consistent রাখবে। Foreground object বড় হবে, দূরের object ছোট হবে; কিন্তু perspective ভুল করে character-কে বাড়ি/দরজার চেয়ে অস্বাভাবিক বড় বা ছোট করবে না।

---

# 1. Visual direction lock

## 1.1 Original style recipe

**Bengal Lived-in Motion Storybook**-এর মূল ভারসাম্য:

- Character: low-to-medium complexity, clean shapes, unique silhouette, expressive eyes/brows/mouth, clear hands and feet.
- Acting: breath, gaze shift, head/shoulder turn, weight transfer, gesture, anticipation, follow-through, listening reaction.
- Environment: three readable planes—background, midground, foreground; architecture ও props location-specific.
- Texture: wood grain, tin seams, brick mortar, mud plaster, cotton folds, sari weave/motif, ceramic glaze, paper edge, soil/puddle/water ripples—সব selective, surface-specific.
- Lighting: time-of-day ও practical source অনুযায়ী; সব scene-এ heavy vignette বা একই spotlight নয়.
- Camera: establishing wide, two-shot, OTS, profile, close-up, insert, tracking, restrained push-in; প্রতিটি move-এর emotional/narrative reason থাকতে হবে.
- Editing: story beat-এর প্রয়োজনে cut; shot duration audio ও acting-এর ওপর নির্ভরশীল, fixed average নয়.

## 1.2 Palette application

Style Bible-এর proposed base palette ব্যবহার করো, কিন্তু প্রতিটি scene-এ একই ratio-তে mechanically নয়:

| Colour | HEX | Use in this story |
|---|---|---|
| Ink Slate | `#283B42` | outline, deep shadow, iron/grill details |
| Warm Ivory | `#EDE1CA` | interior wall highlights, paper, tea steam contrast |
| River Teal | `#648F89` | selected wall/fabric/environment accents |
| Terracotta | `#B95F49` | brick, clay, warm clothing accent |
| Mustard | `#D5A94F` | old warm objects, sunlight accents, small prop details |
| Leaf Green | `#748B5F` | courtyard plants, vegetables, foliage |

Colour distribution হবে scene-specific. Old cup-এর cream/ochre glaze, blue sari-এর restrained deep indigo/river-blue, নতুন cup-এর lighter blue—এগুলো continuity cue; কোনো neon/saturated palette নয়.

## 1.3 Original graphic language

- Main title card বাধ্যতামূলক নয়। Hook-এর আগে visual pause বা আলাদা title slate ঢুকিয়ে audio-র emotional opening নষ্ট করবে না।
- যদি channel title/episode title যোগ করা হয়, সেটি project-এর নিজস্ব Bengali typography system-এ হবে; reference-এর plaque/placement/colour pairing copy করা যাবে না।
- Dialogue bubble খুব selectively ব্যবহার করবে। Custom warm-ivory paper-like bubble বা compact rounded speech tag; Ink Slate outline; subtle offset shadow; simple tapered pointer. Reference bubble-এর exact shape, dimensions, tail placement বা pop animation পুনরাবৃত্তি নয়।
- Bubble text 1–2 short lines, 1080p-তে সাধারণত 30–38 px range; actual font test করে readability নিশ্চিত করবে।
- Bubble speaker-এর মাথা ঢাকবে না, face/eye/hand action cover করবে না; tail tip speaker-এর mouth/chest line-এর দিকে থাকবে। Listener-এর দিকে tail কখনো যাবে না। Bubble একসঙ্গে একটির বেশি নয়, যদি না দুইজনের simultaneous dialogue বাস্তবে থাকে এবং composition পরিষ্কার থাকে।
- Narrator-এর প্রতিটি বাক্য bubble-এ লিখবে না। Bubble কেবল key direct utterance-এর selected visual accent; full subtitle নয়।

---

# 2. Cast design & acting bible

প্রতিটি recurring character-এর front, 3/4, side, back, expression, sitting, walking, hand/prop-contact, mouth-shape sheet তৈরি করবে। নিচের design হলো এই production-এর original art direction; বয়স/পোশাকের ক্ষুদ্র detail artist design decision, তাই script-এর তথ্যের সঙ্গে বিরোধ করা যাবে না।

## 2.1 মিতু — protagonist / narrator’s younger self and present self

- **Role:** নিজের মায়ের দ্বিতীয় বিয়ে মেনে নিতে না পারা মেয়ে; পরে grief ও loneliness-এর দুই দিক বুঝে acceptance-এ পৌঁছায়.
- **Silhouette:** medium-height, slightly narrow shoulder, কোমল কিন্তু adult proportion; মাথা body-এর তুলনায় সামান্য বড়, কিন্তু সব character-এর মতো এক shape নয়.
- **Face:** expressive almond/oval eyes; brow shape clear; small defined nose; mouth shape 5–7 key phoneme/expressive poses. Emotion চোখে বেশি, অতিরঞ্জিত মুখভঙ্গি নয়.
- **Hair:** dark hair low bun/clip, সামনের কিছু loose strand; সময়/scene অনুযায়ী consistent. Wedding-memory/younger version-এ hair slightly fuller; present-day rig একই পরিচয় রাখবে.
- **Wardrobe:** present household look—muted teal/cream cotton salwar-kameez বা understated printed cotton outfit; rust/terracotta accent scarf/dupatta. গ্রামের বাড়িতে গেলে একই palette-র modest sari/salwar continuity; event-এ পোশাক পাল্টালে explicit scene transition থাকবে.
- **Acting arc:** শুরুতে হাত/কাঁধে সংকোচ, কাপের দিকে অতিরিক্ত protective gaze; মায়ের কথায় jaw tight, shoulders raised; পরে চুপ, gaze নিচে; শেষদিকে shoulders open, হাত নরম, মায়ের আঁচল গুছিয়ে দেওয়ার সময় ধীর যত্ন.
- **Key physical motifs:** কাপের ফাটল আঙুলে ছোঁয়া; phone নামানোর পর বুকের কাছে হাত; কথার সময় হাত গুটিয়ে নেওয়া; শেষ দৃশ্যে আঁচল ঠিক করতে দুই হাতের gentle, precise motion.

## 2.2 আমেনা — মিতুর মা

- **Role:** স্বামীকে হারানোর পর দীর্ঘ একাকিত্বে থাকা, পরে সঙ্গী হিসেবে করিমকে গ্রহণ করা নারী; আনোয়ারকে ভুলে যান না.
- **Silhouette:** বয়স বোঝায় এমন soft rounded torso ও একটু forward-set shoulder; চলাফেরা ধীর, কিন্তু অসহায় নয়. হাতের কাজের দক্ষতা visible.
- **Face:** gentle eyes, subtle lower eyelid, fine forehead/cheek marks; হাসি চোখে পৌঁছায়. Sadness-এ শুধু চোখে পানি নয়—কাঁধের সামান্য ভাঁজ, কথা বলার আগে থামা.
- **Hair:** grey/black mix, neatly tied low bun; বাড়ির পোশাকে আঁচল মাথায় টানা/কাঁধে—পরিস্থিতি অনুযায়ী, সব scene-এ একইভাবে নয়.
- **Wardrobe continuity:** widow years—faded leaf-green/cream/earth-muted cotton sari with visible woven border; proposal ও wedding scene-এ নতুন deep-but-muted blue sari; later scenes-এ সেই একই blue sari বিশেষ দিনে আবার, everyday scene-এ regular sari.
- **Acting arc:** একাকিত্ব লুকিয়ে care দেখানো; বিয়ের কথা বলার সময় আঁচল আঙুলে পেঁচানো; অপমানের মুখে চোখ তুলতে সময় নেয়; final act-এ স্বচ্ছন্দ হাসি ও playful scolding ফিরে আসে.
- **Key motif:** শাক বাছা, চা দেওয়া, চশমা যত্নে রাখা, আঁচলের ভাঁজ, কাপ ধোয়া.

## 2.3 আনোয়ার হোসেন — মিতুর বাবা (memory/flashback only)

- **Role:** ছোট মুদি দোকানদার, নীরব স্নেহের মানুষ; মৃত্যুর পরেও পরিবারের স্মৃতিতে উপস্থিত.
- **Silhouette:** solid, slightly broad torso; grounded stance; calm head shape. Middle-aged version and late-life photo version একই মুখের family resemblance রাখবে.
- **Face:** warm eyes, mild smile, subtle moustache/clean-shaven choice একবার final করে সব angle-এ consistent রাখবে; glasses আলাদা prop, মাথায় তুলে রাখার habit reference.
- **Wardrobe:** modest cotton shirt, lungi/pants according to chosen period/location, simple sandal. No exaggerated costume; দোকানদারের practical clothing.
- **Acting:** হাত দিয়ে ছোট জিনিস এগিয়ে দেওয়া; রাকিবকে tease করার সময় চোখের কোণে হাসি; বিদায়ের সময় মেয়ের মাথায় হাত রাখার আগে কোমর সামান্য ঝুঁকানো.
- **Memory treatment:** flashback-এ warm natural memory tone, কিন্তু অতিরিক্ত glowing ghost effect নয়. Death-এর পরে তিনি বাস্তবে উপস্থিত নন; কেবল photo, glasses, cup ও স্মৃতির মাধ্যমে visual presence.

## 2.4 রাকিব — মিতুর ছোট ভাই

- **Role:** শৈশবের দুষ্টুমি থেকে ঢাকায় ব্যস্ত adult; অর্থ পাঠায় কিন্তু সময়/সঙ্গ দিতে পারে না.
- **Silhouette:** child version ছোট, bouncy; adult version slim-to-average build, slightly hurried posture.
- **Wardrobe:** child: simple shorts/shirt or panjabi; adult: city-work shirt, practical trousers/bag. Dhaka label ছাড়া generic skyline নয়—phone call-এ screen split বা modest rented room/office corner যথেষ্ট.
- **Acting arc:** childhood complaint exaggerated puffed cheeks; chocolate পেয়ে joy jump; adult phone scene-এ প্রথমে defensive, প্রশ্নের পর silence ও eyes down.

## 2.5 মাহবুব — মিতুর স্বামী

- **Role:** শান্ত, grounded voice; মিতুকে অন্যের ইচ্ছা বিবেচনা করতে বলেন.
- **Silhouette:** stable, relaxed posture; Mitu-র তুলনায় সামান্য taller. Face calm, brow movement restrained.
- **Wardrobe:** simple home cotton shirt/panjabi; no flashy urban coding.
- **Acting:** কথা বলার সময় Mitu-র দিকে body turn; প্রথমে শোনে, interruption করে না; হাত open palm-এ রাখে, finger wag বা lecture pose নয়.

## 2.6 পিউ — মিতুর মেয়ে

- **Role:** শিশুর সরল প্রশ্নে মিতুর ভিতরের দ্বন্দ্ব উন্মোচিত হয়.
- **Silhouette:** ছোট body, rounder head, lively but not hyperactive. Approximately early-primary-school child look; exact age story-তে বলা নেই, তাই design consistent রাখবে, age label দেবে না.
- **Wardrobe:** mustard/cream cotton frock বা simple top-skirt; hair clip/ponytail, small local details.
- **Acting:** প্রশ্ন করার আগে adult-এর মুখের দিকে সরাসরি তাকায়; curious head tilt; প্রশ্নের পর Mitu-র প্রতিক্রিয়া বুঝতে নীরব থাকে. শিশুকে অতিরিক্ত নাটকীয় বা preachy করবে না.

## 2.7 করিম সাহেব

- **Role:** স্টেশনারি দোকানের মালিক; ভুলোমনা, শ্রবণশক্তি কিছুটা কম, কিন্তু সংবেদনশীল ও সম্মানজনক.
- **Silhouette:** gently stooped, soft broad middle, হাঁটার সময় ছোট steps; body যেন frail stereotype না হয়.
- **Face:** thick glasses (stable frame shape), grey hair, fine wrinkles; eyes kind, often searching. Glasses মাথায় তুলে চশমা খোঁজার comedy visual later callback.
- **Wardrobe:** pale warm-ivory/soft teal panjabi or simple shirt, dark muted lower garment, ordinary sandals; stationery-shopkeeper practicality.
- **Acting:** মিতুর সামনে কপালের ঘাম মুছে nervous; কথা বলার সময় chin slightly lowered; নিজের জায়গা নিয়ে জোর করেন না; শেষদিকে বাজারের ব্যাগ, পুতুল, ভুলে যাওয়া কাঁচা মরিচ নিয়ে playful embarrassment.

## 2.8 শিউলি — করিম সাহেবের মেয়ে

- **Role:** নিজের মায়ের স্মৃতি হারানোর ভয় প্রকাশ করে; মিতুর মতোই conflict অনুভব করে.
- **Silhouette:** adult female, composed posture, slightly reserved; Mitu-র চেয়ে আলাদা hair/shape silhouette.
- **Wardrobe:** muted terracotta/cream sari or modest printed dress; no over-styling.
- **Acting:** হাত ধরে কথা বলার আগে permission-like hesitation; চোখে পানি জমলেও কাঁদতে ভেঙে পড়ে না; sewing-machine-এর কথা বলার সময় gaze দূরে ঘরের কোণায়.

## 2.9 Relationship scale chart

সাধারণ standing wide shot-এ relative height/scale:

- Karim ~ Mitu-এর সমান বা সামান্য খাটো due to stoop.
- Amena Mitu-এর চেয়ে সামান্য খাটো.
- Anwar broad but not giant; household door/window proportions correct.
- Rakib child version Piu-এর চেয়ে বয়সে বড় child; adult version Mitu-এর কাছাকাছি height.
- Piu-এর head/torso proportion childlike; adult scale নয়.
- All characters must fit doors, chairs, tables, shop counters and room heights plausibly.

---

# 3. Location and asset bible

## 3.1 Mitu’s present-day kitchen

**Look:** modest Bangladeshi household kitchen, not a generic western kitchen. Frame uses a 3-plane layout.

- Background: warm ivory painted wall with small repair patches; high grilled window; one old calendar or simple wall hook only if scene needs it.
- Midground: counter/shelf, steel plates, ceramic jars, water filter/covered jug; gas stove or household cooking surface; fridge at a believable scale.
- Foreground: sink/wash basin, draining rack, folded cotton towel; old tea cup is hero prop.
- Materials: steel brushed highlight, ceramic glaze, slightly worn counter, cotton towel weave, wall paint wear. Keep detail low around Mitu’s face.
- Ambient motion: subtle curtain edge or outside leaves; kitchen fan only if visible and not distracting.

## 3.2 Amena’s village home

- Architecture: rural Bangladeshi home with plastered/brick wall, tin or mixed roof, shaded veranda, courtyard, practical door/window, visible drainage/water jar. Avoid postcard stereotype or random bamboo huts if the house is established as a lived-in family home.
- Courtyard: uneven earth/concrete mix, leafy plants, water pot, vegetable basket, low stool, occasional clothesline; use only what scene needs.
- Veranda: wooden/metal chair, low shelf, old wall hook, photo frame location, practical fan if interior shot.
- Interior: simple but inhabited—wooden shelf, steel/glass utensils, mosquito net folded in corner if useful, patterned cotton curtain, old trunk, framed family photo.
- Roof texture: tin seams and subtle weathering; rain scenes must show roof geometry matching the same house.
- Ground plane: foot contact, chair legs and prop shadows align; never let characters float.

## 3.3 Anwar’s old grocery shop

- Small local মুদি দোকান: simple wooden counter, shelves of jars/tins, hanging sachets, biscuit tins, weighing scale, ledger, modest hand-painted signboard in Bengali.
- Goods are grouped logically; not every shelf filled with illegible random text.
- Warm daylight from shop entrance; outside glimpses of bazaar lane, bicycle/rickshaw passing occasionally.
- Shop feels small and modest, matching the story's “তেমন লাভ হইত না”.

## 3.4 Karim’s stationery shop

- Clearly distinct from Anwar’s grocery shop: exercise books, pencils, pen jars, paper bundles, school items, ruler, glue, brown wrapping paper, modest glass/wood counter.
- Shop signboard: original, readable Bengali, no real brand logo.
- Karim’s glasses and forgetfulness can be suggested by him searching for glasses while they rest on his head, but this gag should be used once or twice only.

## 3.5 Hospital corridor

- Bengali district/municipal hospital feeling: pale muted wall, bench, corridor depth, notice board, window grills, distant staff silhouettes. Avoid graphic medical equipment or melodramatic trauma visuals.
- Lighting: cool daylight/tube light; subdued palette.
- The emotional focal point is Amena holding the glasses, not blood, medical machinery or a visible body.

## 3.6 Mitu’s home living area

- Modest contemporary Bangladeshi home; sofa/chair, centre table, curtain/window grill, wall clock, school bag/toy of Piu. Household detail suggests family life.
- Mahbub conversation shot should feel quiet and domestic, not like a staged counselling office.

## 3.7 Dhaka visual treatment

- Do not use generic skyline, skyscraper montage or exaggerated traffic to signal Dhaka.
- Rakib’s phone call can be staged in a compact rented-room/work corner: metal rack, desk, bag, paperwork, window light; the location is conveyed by performance and call context, not cliché.

## 3.8 Local market lane

- Small Bangladeshi bazaar lane with stationery store, vegetable baskets, a rickshaw/van passing in deep background, overhead cables, signboards, puddle/dust depending on weather.
- Distinct lanes and shop orientations must stay consistent across the Karim and frame-buying scenes.

---

# 4. Hero prop continuity ledger

Hero objects carry the emotional logic. Every shot must use the same prop design, not regenerate a slightly different version.

| Prop ID | Object | Design lock | Continuity rule |
|---|---|---|---|
| P01 | Anwar’s cracked tea cup | old cream/ochre ceramic cup, single visible hairline crack on one side, slightly worn rim, modest handle | Crack stays on the same side in every angle. Never use as an active drinking cup after it is placed on the shelf; it is kept as memory. |
| P02 | Anwar’s glasses | old dark/slate frame, one temple slightly loose | At hospital Amena carries them. Later they may appear only if scene supports; no magical movement. |
| P03 | Anwar’s framed photo | modest older portrait, Anwar recognisable, frame initially worn/damaged | Photo remains in same wall location at Amena’s home. Old frame damage is visible before market repair; new frame appears only after purchase. |
| P04 | Karim’s blue sari | muted deep blue/indigo cotton sari with subtle woven border, not glossy bridal costume | Amena wears it at wedding and final sari-adjustment scene. Pleat/pallu may be messy in wedding photo, then neatly adjusted at ending. |
| P05 | New blue tea cup | lighter blue ceramic cup, visibly different shape from P01 | Appears beside old cup only after Mitu returns post-wedding. Final tea goes in new cup, not P01. |
| P06 | Shiuli’s mother’s sewing machine | old black/dark green manual sewing machine with worn metal plate and fabric/thread remnants | Remains in the corner of Karim/Shiuli family home; not removed. Symbolic parallel to P01. |
| P07 | Piu’s doll | small cloth/plastic doll in a bright but muted dress | Karim brings it from bazaar for Piu; appears only after that moment. |
| P08 | Garland | white gandharaj flower garland | Appears at Anwar’s death anniversary in front of photo; flowers stay fresh enough for the morning scene. |
| P09 | Vegetable basket | woven basket with leafy greens | Used in Amena courtyard opening; position and contents consistent within that scene. |
| P10 | Phone | Mitu’s modern basic smartphone; Amena’s simple phone | Call direction/audio source clear. No impossible screen-facing text. |
| P11 | Tea service | kettle/teapot or saucepan, saucers, everyday cups | Keep same set design in Amena’s home; P01 and P05 remain separate. |
| P12 | Market frame | new modest wood frame | Bought after anniversary sequence; installed around P03 before the final scene. |

**Source-script continuity warning — P01:** opening passage places Anwar’s cracked cup in Mitu’s own kitchen; the later return passage finds Anwar’s old cup on Amena’s shelf. The script does not explain how the cup moves between the two homes. This storyboard deliberately preserves both narrated locations but does **not** invent an on-screen transfer, create two simultaneously visible copies, or change the cup design. Treat the two appearances as the same visual motif with a match-cut correspondence across the time gap. Before final picture lock, the writer may clarify the cup’s ownership/location in the script if literal prop continuity is required. Until then, the agent must not add an unsupported scene claiming who moved it.

**Hard continuity rule:** P01 old cup, P05 new blue cup, P03 Anwar’s photo, P04 blue sari and P06 sewing machine are not decorative props. They are narrative evidence. The agent must inspect their exact position/shape/colour across adjacent shots and final renders.

---

# 5. Camera, blocking, acting and speech-bubble grammar

## 5.1 Camera vocabulary

Use the shot types below, but avoid mechanical patterning. Do not cut after every sentence. Let an emotional action finish before cutting.

- **Establishing wide:** establishes time, geography and environmental life.
- **Wide master:** contains all active characters and important props in a coherent spatial map.
- **Medium two-shot:** conversation and relationship.
- **Over-the-shoulder (OTS):** speaker/listener relation; eyeline must match.
- **Profile two-shot:** emotional distance or connection.
- **Single medium:** one character reacting or speaking.
- **Close-up:** eyes, hands, face; used sparingly for major realization.
- **Insert:** cracked cup, glasses, photo, sari edge, sewing machine, garland, new frame.
- **Tracking/pan:** only when character travels or the viewer must discover the environment.
- **Static hold:** intentional pause, silence, listening or emotional aftermath; never a lazy substitute for staging.

## 5.2 Blocking rules

- Character who speaks looks at the intended listener or object, not at camera.
- Listener receives an independent reaction beat; do not make all cast members blink/nod at once.
- Dialogue two-shots need clear screen direction: if Mitu is frame-left facing right, Amena is frame-right facing left, maintain that axis unless an establishing/reverse setup justifies crossing.
- For prop actions, show anticipation → reach → contact → grip → action → release/settle. Do not teleport props into a hand.
- Sitting/standing must show hip/leg contact and chair weight. Feet must meet floor baseline.
- Use staggered movement: not every character moves on the same frame.

## 5.3 Bubble placement algorithm

- Bubble occupies negative space, normally above shoulder line but not directly on top of the hair silhouette.
- Tail tip points to speaker’s mouth-side/chest-side, never the listener.
- Maintain at least 28–40 px visual gap between bubble and head silhouette; bubble tail can approach but never cover eyes/forehead.
- If speaker is frame-left, place bubble top-left/upper-mid when clear; if speaker is frame-right, use upper-right/upper-mid. Reverse if that side contains a lamp/window/sign/important prop.
- Bubble should not cover hand action, photo, cracked cup, or the prop that the current line refers to.
- For phone conversations, bubble can be positioned near the phone-side portrait but pointer must lead to the actual voice source in the composition; do not visually point at a phone receiver if Amena is the speaker and the face is shown separately.
- Never show two bubbles over two heads just to display all dialogue. Pick the current speaker only.
- Bubble text must be exact or lightly shortened without altering meaning. No spelling errors in Bangla.

## 5.4 Lip-sync policy

Narration voice-over is the master. Lip-sync rules are in §0.2. Character mouth should not flap continuously just because audio is present. If the TTS is a single narrator, use acting poses/reactions and selected bubble text; do not fake a multi-speaker voice performance.

---

# 6. Storyboard — sequence and shot plan

**Important:** Panels are visual units, not predetermined shot durations. Use actual audio anchors to decide the frame range. When a shot is held across multiple spoken lines, maintain purposeful acting and subtle environmental life; do not loop an identical idle pose.

## ACT I — The cup, the phone call, and the absence

### SEQUENCE 01 — Cold open: the daughter who did not go

**Narrative purpose:** Opening hook must feel intimate and specific. Establish the cracked cup as the story’s emotional key before explaining the family history.

#### S01 — Hook: “আমি নিজের আম্মার দ্বিতীয় বিয়েতে যাইনি।”
- **Frame/shot:** Medium-wide, eye-level, 35–40 mm equivalent feel; locked opening for a brief beat, then an almost imperceptible motivated push-in if the audio’s opening emphasis supports it.
- **Composition:** Mitu at `x=690`, feet baseline `y=1010`; kitchen sink/counter occupies `x=170–760`; right side `x=1120–1740` holds grilled window and cool daylight. Mitu is not centred like a posed portrait; she is slightly left of centre, body in 3/4 facing the sink.
- **Action:** Start with Mitu already washing the old cup, not standing idle. Her left hand steadies the cup at the base; right hand wipes it with a damp cloth. She pauses mid-wipe on the hook line. Her gaze remains on the cup; no camera eye contact.
- **Expression:** restrained sadness hidden under a practical task. Eyebrows barely draw inward; jaw relaxed but lips pressed lightly.
- **Background:** modest Bangladeshi kitchen with steel utensils, water jug, draining rack, small window grill and faint outdoor leaf motion. No random wall posters or excessive decorative clutter.
- **Audio:** exact hook line. Do not add a title card before it. Let the line land over this image.
- **Bubble/lip-sync:** no bubble; narration only, no lip-sync.
- **Continuity:** P01 is already in her hands; crack side faces camera only enough to read but not fully reveal yet.

#### S02 — The crack on the cup
- **Frame/shot:** Insert close-up of P01, shallow visual depth created by layered shape focus, not photoreal blur.
- **Composition:** cup centre `x=940`, held low-mid frame `y=570–810`; Mitu’s hands enter from lower-left/right. The crack is on the cup’s established side and catches a thin highlight.
- **Action:** Cloth moves once across the rim; Mitu notices the crack and slows. Her thumb stops short of rubbing over it, then gently traces just beside the crack. Water beads move down the glaze; do not make the crack grow or change position.
- **Camera:** subtle 3–4% push-in over the audio phrase about the cup being old/cracked; no shake.
- **Sound:** very quiet water/cloth contact only if it does not compete with voice.
- **Continuity:** P01 dimensions, handle direction and crack location are locked. No tea steam; this cup is being washed, not used for drinking.

#### S03 — The cup returns to the shelf
- **Frame/shot:** Medium shot, slight profile.
- **Composition:** shelf in upper-right third `x=1260–1620`, Mitu lower-left `x=620`; shelf height `y=480–650`. The cup must visibly fit on shelf at human reach height.
- **Action:** Mitu dries the cup, opens the cabinet/shelf with one hand, places P01 carefully on the same shelf position, adjusts its orientation so it sits stable, then closes the door softly. The movement is slow and habitual, not ceremonial.
- **Expression:** a tiny private pause after releasing the cup; gaze lingers before she turns away.
- **Background motion:** curtain edge shifts slightly; distant leaves outside move subtly.
- **Camera:** static. Cut only after cup is secure and hand withdraws.
- **Audio:** line about washing it from time to time and feeling Abba remains in the house while the cup exists.
- **Bubble:** none.

#### S04 — The phone interrupts
- **Frame/shot:** Medium single, 3/4 angle from behind/side.
- **Composition:** Mitu at `x=760`, phone/counter at `x=940`, window behind-right. Her body faces counter; head turns toward phone on vibration/ring. Keep open space upper-right for a possible small call cue only if needed.
- **Action:** Phone buzzes on the counter; Mitu first looks at it, then wipes one hand on towel before picking it up. No instant phone teleport to ear.
- **Expression:** neutral household focus changing to alert recognition.
- **Audio:** “সেইদিন দুপুর বারোটার দিকে…” anchor. If actual narration mentions 12 noon, use bright late-noon window light; no digital clock insert unless readable and correct.
- **Text/bubble:** no caller text overlay. Show call UI only if UI can be authored cleanly and not distract.

#### S05 — Two ends of the call
- **Frame/shot:** A/B visual coverage: Mitu medium at home → Amena medium at village home. Prefer a clean cut between locations, not a split-screen unless the audio/visual edit clearly benefits.
- **Composition A:** Mitu at `x=620`, phone to right ear, looking toward window at `x=1260`; body still angled to kitchen. `feetY=1010`.
- **Composition B:** Amena in her village-home veranda at `x=1240`, phone to left ear, seated on a low chair `x=1180`; courtyard visible left. Her gaze toward empty courtyard, not camera.
- **Action:** Mitu listens first; Amena waits a short beat before speaking. Amena’s thumb rests on phone edge; her free hand folds sari end loosely.
- **Bubble:** only on the shot where “মিতু, তুই কি আসতেছিস না মা?” is actually spoken in the TTS sequence, place one pale-ivory custom bubble upper-left of Amena’s head, tail to her mouth. Never place it over her grey bun.
- **Lip-sync:** if audio is a single narrator, no phoneme sync; if a character voice exists, Amena gets lip-sync only for this line.
- **Continuity:** phone direction and hand remain consistent through the call.

#### S06 — The excuse
- **Frame/shot:** Medium close-up on Mitu, window in soft background.
- **Composition:** Mitu face at `x=830`, eye-line angled to the window `x=1360`; phone visible at cheek. Leave upper-left negative space for Mitu’s one speech bubble.
- **Acting:** On “শরীরটা ভালো লাগতেছে না,” Mitu looks outside, not directly into camera. She pauses before “যাইতে পারব না”; thumb presses the phone edge a little tighter. This is a lie told softly, not a theatrical villain expression.
- **Bubble:** one custom bubble upper-left, tail points toward Mitu’s mouth-side. It may show the short exact line “আজকে শরীরটা ভালো লাগতেছে না।” only if the final audio contains the line as direct speech and the graphic remains readable.
- **Camera:** locked medium close-up; let her eyes move before cutting.

#### S07 — A mother’s ordinary care
- **Frame/shot:** Return to Amena, medium shot, then brief hand insert.
- **Composition:** Amena frame-right `x=1280`; fridge/kitchen doorway deep-left. Her gaze stays on the phone. One hand rests on lap; other holds phone.
- **Action:** She absorbs the refusal without visible anger. She looks briefly toward a small food container/fridge direction as she mentions Piu’s meal and fish; her expression shifts from disappointment to practical maternal care. Do not make her cry.
- **Bubble:** bubble only for first direct question or one concise care line, not all of her sentence. Pointer to Amena, bubble in upper-right if left has doorway/face obstruction.
- **Audio:** allow “পিউরে সময়মতো খাওয়াইয়া দিস… ফ্রিজে মাছ…” to continue naturally over her small domestic gesture.
- **Background:** village house veranda/interior threshold, steel bowl, folded cloth; not a modern kitchen inconsistent with her established home.

#### S08 — After the call
- **Frame/shot:** Medium-wide, static hold.
- **Composition:** Mitu centre-left `x=760`; phone lowered to chest. Empty counter and shelf create negative space right. P01 is visible only if the camera axis can show the shelf without breaking kitchen geography.
- **Action:** She lowers the phone slowly; her shoulders drop. One hand comes to sternum for a brief breath, then falls. She cannot decide whether to be angry or guilty. Her eyes flick once toward P01’s shelf and away.
- **Expression:** confused anger, inwardly directed; no exaggerated sobbing.
- **Camera:** restrained 3–5% push-in only if audio has the “বুকটা হু হু” emotional rise; otherwise static hold.
- **Bubble/lip-sync:** none. This is narration over internal reaction.

---

## ACT II — Anwar: affection in small things, then loss

### SEQUENCE 02 — The small grocery shop

#### S09 — Anwar’s shop at closing time
- **Frame/shot:** Establishing wide, eye-level, slight 3/4 view from bazaar lane.
- **Composition:** shopfront spans `x=300–1450`; Anwar inside behind counter at `x=1020`, body 3/4 turned toward shelves. Doorway on left gives depth; rickshaw/van passes far background at `y=720` only once, small and slow.
- **Environment:** hand-painted Bengali sign, stacked jars, biscuit tin, scale, ledger, a few hanging sachets. Wooden shelves show grain and worn edges; ground has dust/paving changes. Keep labels non-branded and readable only if intentionally written.
- **Action:** Anwar closes ledger, straightens a jar, turns a small sign/door shutter to indicate closing. His movement has economical familiarity.
- **Lighting:** late afternoon warm light entering from street-left, interior cooler but still warm.
- **Audio:** narration introduces Anwar Hossain and the modest grocery business.
- **Bubble:** none; narration-only.

#### S10 — Something for Mitu
- **Frame/shot:** Medium tracking from shop doorway toward lane, then cut to Anwar’s hand with a small paper packet.
- **Composition:** Anwar enters from left `x=260`, walks right toward home direction; bag/packet in right hand at thigh level. Keep the packet visible but not oversized.
- **Action:** He checks the packet once while walking, smiles privately, adjusts his grip. Walk cycle must have planted feet and body weight transfer; no sliding. A small shoulder sway and hand counter-swing are enough.
- **Props:** alternate sweet items across implied days—jalebi, orange, chocolate. Do not show three items in same hand at once. For the primary visual, use one folded paper packet with a hint of orange/jalebi inside.
- **Audio:** “কখনো গরম জিলাপি, কখনো কমলা, কখনো ছোট একটা চকোলেট.” Use a short visual montage only if narration cadence supports it; no rapid repetitive cuts.

#### S11 — Rakib complains
- **Frame/shot:** Childhood home interior, medium two-shot at child eye level.
- **Composition:** Anwar frame-right `x=1210`, adult standing slightly stooped toward children; child Rakib frame-left `x=560`, feet `y=980`; Mitu as child may sit/stand beside Rakib at `x=850`, a little behind. Maintain equal sibling dignity; do not make Mitu a passive prop.
- **Action:** Rakib puffs cheeks, folds arms, shifts one foot. Anwar listens, eyebrows lift with amusement. Child Mitu glances between them.
- **Bubble:** Rakib’s bubble at upper-left `x=180–700`, tail to Rakib; Anwar reply in a later single bubble upper-right, tail to Anwar. Never show both at once.
- **Lip-sync:** only if character dialogue track exists; single narrator = no phoneme lip-sync.

#### S12 — The chocolate in the pocket
- **Frame/shot:** Insert-to-medium reveal.
- **Composition:** Start tight on Anwar’s shirt/panjabi pocket; Rakib’s small hand enters from frame-left and finds the chocolate. Pull/cut to Rakib’s delighted face at `x=720`; Anwar at `x=1240` watches.
- **Action:** Rakib reaches carefully, pulls one chocolate, then a small joyful bounce with both feet landing. Avoid high floating jump; show anticipation, lift, landing and settling. Anwar’s smile grows after the child’s reaction.
- **Background:** same home interior as previous shot; no location jump.
- **Camera:** short cut-in only; do not whip-zoom.
- **Continuity:** chocolate count stays one in the pocket and one in Rakib’s hand.

### SEQUENCE 03 — The wedding farewell

#### S13 — The rickshaw at the gate
- **Frame/shot:** Wide master, outdoor courtyard/gate.
- **Composition:** rickshaw frame-left to centre `x=260–1160`; young Mitu near it `x=900`, Anwar `x=1200` but leaning toward her. Family background reduced to silhouettes/one relative if needed, not a busy crowd.
- **Environment:** Bangladeshi wedding departure context through modest flower string, decorated rickshaw hood, a few relatives, courtyard boundary, no generic palace decoration.
- **Action:** Mitu is about to board. Anwar holds rickshaw hood with one hand for stability, bends to place other hand on her head. She pauses mid-step, body leaning back toward him. Weight and contact clear.
- **Audio:** wedding-day farewell line. If the narration says the door will never be closed, hold the hand-on-head gesture long enough to read.

#### S14 — The promise
- **Frame/shot:** Medium close two-shot, side angle.
- **Composition:** Anwar frame-right, Mitu frame-left, heads separated. Anwar’s hand rests on Mitu’s head; his shoulder/arm forms a protective diagonal. Leave upper-right negative space for his bubble.
- **Expression:** Anwar warm but serious; Mitu’s eyes slightly wet, mouth held. She looks at her father, not the viewer.
- **Bubble:** selected line “আব্বার ঘরের দরজা কোনোদিন তোর লাইগা বন্ধ পাবি না।” in one custom bubble above/right of Anwar; tail to his mouth. Do not put bubble on the rickshaw hood or over Mitu’s face.
- **Camera:** slight push-in as the promise lands; stop before it becomes melodramatic.
- **Continuity:** Anwar’s clothing/face must match the memory version; rickshaw hood remains in same position.

### SEQUENCE 04 — The hospital corridor

#### S15 — Arrival too late
- **Frame/shot:** Establishing corridor wide, then medium on Mitu entering.
- **Composition:** long corridor vanishing depth from `x=150` to `x=1770`; bench on right at `x=1180`; Amena seated near far-mid `x=1120`, head bowed. Mitu enters from deep-left, moves toward Amena.
- **Lighting:** muted cool tube/daylight, pale slate/ivory; avoid harsh horror lighting.
- **Action:** Mitu’s steps quicken for first two beats, then slow when she sees Amena. Her bag swings with momentum and settles. No rushing through walls or instant position jump.
- **Audio:** line that she reached hospital after everything was over.
- **SFX:** footsteps extremely low; corridor ambience low.

#### S16 — The embrace and the glasses
- **Frame/shot:** Medium two-shot from side; do not stage a front-facing crying tableau.
- **Composition:** Amena seated on bench frame-right; Mitu kneels/leans in from frame-left, arms around her. Mitu’s head near Amena’s shoulder; Amena’s hand remains around a small bag.
- **Action:** Mitu breaks down and grips her mother; Amena initially does not return the embrace fully, as if her body is numb. Then her free hand touches Mitu’s back. Her eyes are dry at first.
- **Prop insert:** camera cuts to P02 glasses partly visible in Amena’s open bag. One temple is visibly loose. Avoid showing Anwar’s body.
- **Bubble:** Amena’s quiet line about the glasses may be shown in a small bubble near her shoulder, tail to her; use low-contrast cream fill, not a shout bubble.
- **Acting:** Amena speaks practical details because she cannot process loss; Mitu’s sobbing is visible but not grotesque.
- **Continuity:** glasses are in bag, not in Amena’s hand until she removes them. Bag remains on her lap/bench.

#### S17 — Glasses no longer needed
- **Frame/shot:** Close insert on P02 in Amena’s palm, then reaction close-up of Amena.
- **Composition:** glasses centred; Amena’s thumb carefully adjusts the loose temple; background corridor recedes.
- **Action:** fingers stop when the line about him never needing glasses again reaches audio. Amena looks down, then unfocuses beyond frame. No tear drop animation unless the voice delivery clearly supports it.
- **Camera:** static close-up; leave a short audio-silence tail if present.
- **Bubble/lip-sync:** none if it is narration; no fake mouth flap.

---

## ACT III — Eight years of distance

### SEQUENCE 05 — The family disperses

#### S18 — The shop is sold
- **Frame/shot:** Wide at Anwar’s grocery shop, later-day muted light.
- **Composition:** counter now mostly empty; Anwar’s old shelf outlines visible; one buyer/worker silhouette removes a few boxes in the far background. Rakib stands near doorway with a small travel bag.
- **Action:** shutter comes halfway down; a hand removes the old hand-painted sign or covers it. Do not make a big “for sale” billboard unless story requires; visual message is a closing shop.
- **Audio:** shop sold, Rakib moved to Dhaka for work.
- **Transition:** match cut from shop shutter lowering to a bus window/rail or suitcase handle only if visual continuity is clear.

#### S19 — Everyone’s own household
- **Frame/shot:** restrained parallel montage, not a fast stock montage.
- **Composition:** Mitu at her home with Mahbub/Piu in one wide domestic tableau; cut to Rakib’s work bag/room; cut to Amena alone in the village home doorway.
- **Action:** Mitu packs Piu’s food, folds clothes, answers household need; Rakib puts a transfer/phone in calendar context (no readable money number necessary); Amena places two cups but only one is used, then returns one to shelf. Show loneliness without implying neglect is intentional villainy.
- **Camera:** calm cuts aligned to narration phrase; use one wide, one insert, one quiet medium.
- **Continuity:** Amena’s hair/clothing age progression subtle, not a sudden redesign.

#### S20 — Visits become less frequent
- **Frame/shot:** fixed composition of Amena’s front veranda at different seasonal moments, with gentle visual time jumps.
- **Composition:** Amena in the same veranda chair `x=1120`; door behind `x=1400`; empty gate at `x=300`. Mitu appears at gate only in first beat, then later absent.
- **Action:** first visit, Mitu arrives with bag and sits; later she leaves after a shorter stop; subsequent shot shows calendar pages/seasons or changing rain/sunlight while Amena returns to same chair. Do not animate calendar pages as unreadable flicker.
- **Motion:** environmental life—leaf movement, shifting sunlight, distant bicycle, a bird—different on each seasonal state. Amena does not repeat one robotic idle loop.
- **Audio:** weekly → monthly → every two months. Visual time passage follows the exact wording.

### SEQUENCE 06 — The rainy night call

#### S21 — Storm outside the house
- **Frame/shot:** Exterior establishing night, mild low angle from courtyard.
- **Composition:** Amena’s house occupies midground `x=450–1500`; tin roof lines readable; rain foreground diagonal with varied speed; one warm window rectangle `x=1050,y=450`; small courtyard puddles near `y=900`.
- **Lighting:** cool blue/teal ambient, one restrained warm interior practical light. Roof rain highlights follow the roof plane.
- **Action:** rain visibly hits tin roof, gutter edge and courtyard; no random lightning flashes unless audio supports thunder. Tree leaves react to wind in a different rhythm from the rain.
- **Audio:** “এক রাতে বাইরে তুমুল বৃষ্টি…”

#### S22 — Mother listening to the tin roof
- **Frame/shot:** Interior medium-wide, side view.
- **Composition:** Amena at `x=1040`, sitting near the window/veranda opening; phone at her ear; empty second chair in left-midground `x=600`; tin roof underside visible along top frame. Warm bulb/lantern-type practical source from upper-left, cool rain light from window-right.
- **Action:** Amena looks toward roof edge and listens; one hand lightly touches armrest. Rain reflection moves faintly on floor; she is not crying. When she says she is listening to rain, her mouth relaxes into a tiny smile.
- **Bubble:** “অন্ধকারে বইসা বৃষ্টির শব্দ শুনি মা।” may appear once above Amena in the left-side negative space, tail to her. The bubble must not overlap empty chair; empty chair is thematic.
- **Sound:** rain on tin roof low but recognizable; phone line noise barely present.

#### S23 — Mitu asks about the quilt
- **Frame/shot:** medium close on Mitu at home, nighttime.
- **Composition:** Mitu at `x=780`, phone to ear, Piu’s sleeping area visible deeper right `x=1330`; quilt over Piu’s shoulder, not face. A bedside lamp creates warm pool.
- **Action:** Mitu asks if electricity is on; glances at sleeping Piu and checks quilt edge with free hand. The care for her child mirrors Amena’s care for her.
- **Camera:** no push-in if S22 already had movement; hold to keep rhythm varied.
- **Bubble:** one small bubble for Mitu’s question only if needed, placed upper-left away from Mitu’s face and Piu.

#### S24 — Eight years pass
- **Frame/shot:** visual bridge montage using the same house position, not a literal title card.
- **Composition:** veranda/yard remains the spatial anchor. Wet courtyard dries; sunlight angle changes; leaves grow; one old calendar page turns; chair remains. Amena’s posture and hair subtly age.
- **Action:** use three or four clean visual state changes timed to “দেখতে দেখতে আট বছর চইলা গেল.” Do not create a magical fast-aging morph; use match-cut seasons and light changes.
- **Camera:** locked frame or very slow drift. The house itself is a recurring character.
- **Audio:** the eight-year line is the only timing authority.

---

## ACT IV — The proposal and the daughter’s resistance

### SEQUENCE 07 — The courtyard conversation

#### S25 — Amena sorting greens
- **Frame/shot:** Establishing wide, late morning.
- **Composition:** courtyard full view; Amena seated low near `x=1120, feetY=990`, vegetable basket P09 at `x=1280`; doorway/veranda at `x=1480`; Mitu enters from gate at `x=240`, walking toward her.
- **Environment:** banana/leafy plant in far plane, wall texture and tin roof edge, a water pot and low stool; avoid stuffing all Bengali props into frame. Sunlight forms a clear patch on courtyard earth.
- **Action:** Amena separates leaves, discards damaged ones into a small bowl; notices Mitu, raises head and smiles with her eyes, but continues the task until Mitu is close. Mitu slows and bends slightly to greet her.
- **Camera:** small lateral pan following Mitu only while she enters; settle in a two-shot.

#### S26 — Tea on the veranda
- **Frame/shot:** medium two-shot, slightly diagonal, one OTS insert.
- **Composition:** Mitu sits on veranda chair at `x=740`; Amena stands/turns from inside at `x=1260`, serving a cup. Table between at `x=980`, height around `y=760`. Keep body-to-chair contact real.
- **Action:** Amena places cup on table within Mitu’s reach; Mitu receives it with one hand and supports saucer with other. Tea steam subtle and consistent with hot tea. Mitu sits back; Amena lowers herself to floor/low stool only when the line says she sits on the floor.
- **Continuity:** no P05 new blue cup yet; before remarriage, use regular household tea cups. P01 remains on its shelf, not brought to table.
- **Camera:** master two-shot first, then OTS from Mitu to Amena as she prepares to speak.

#### S27 — “তুই রাগ করিস না মা”
- **Frame/shot:** medium close on Amena, slight high angle from seated Mitu’s perspective.
- **Composition:** Amena lower-right `x=1190`, sitting on low stool/floor, Mitu’s shoulder soft foreground-left. A small area of her sari pallu/edge visible near fingers.
- **Action:** Amena rolls the sari edge between fingers, stops, looks up only halfway, then asks permission to speak. She is anxious but not helpless. Mitu’s posture is attentive, cup resting carefully on saucer.
- **Bubble:** short bubble containing “তুই রাগ করিস না মা।” above Amena’s empty-side shoulder, pointer to Amena. Must not cover the fingers wrapping sari edge.
- **Audio:** anchor the visual to the actual pause before proposal.

#### S28 — The proposal
- **Frame/shot:** two-shot with slight push-in, then close-up on Mitu’s listening face.
- **Composition:** Amena frame-right, Mitu frame-left. Eye-line across table at roughly same height; mother’s body lower, daughter seated above her, reflecting the actual staging without humiliating Amena.
- **Action:** Amena takes breath, eyes briefly lower, then says she is thinking of marrying again. On the key word “বিয়া,” she looks at Mitu. Mitu freezes with cup in hand.
- **Expression:** Amena tentative but resolved; Mitu’s eyes widen and brows lift before mouth reacts.
- **Bubble:** one concise bubble near Amena for the direct proposal only. Tail to her mouth. No second bubble on Mitu during the same frame.
- **Camera:** slow push-in of only 3–4%, ending on Mitu’s reaction, not on Amena’s mouth.

### SEQUENCE 08 — Shock, conflict, and loneliness

#### S29 — The cup almost falls
- **Frame/shot:** hand insert → Mitu medium close.
- **Composition:** tea cup at `x=840,y=740`, hand catches it just before the rim tilts too far; tea surface sloshes but does not spill wildly. Mitu’s face visible above in cut to medium close.
- **Action:** finger grip tightens; wrist rotates to stabilize cup; she sets it down carefully but too quickly, saucer makes a small contact sound. Her body leans forward.
- **Continuity:** this is a regular cup from P11 set, not P01 cracked cup or P05 blue cup.
- **SFX:** tiny saucer/cup contact, low level.

#### S30 — Mitu challenges her mother
- **Frame/shot:** medium two-shot, slightly wider than S28; camera remains on one side of 180° axis.
- **Composition:** Mitu left `x=720`, Amena right `x=1260`; Mitu leans forward; Amena keeps hands near lap. Doorway and courtyard background stay fixed.
- **Acting:** Mitu’s voice rises; brows angle inward, jaw tight, one hand opens in disbelief. Do not make her point a finger directly at Amena’s face. Amena’s gaze drops; her shoulders contract slightly.
- **Bubble:** Mitu’s short line “কী কইলা তুমি?” can appear in the negative space above-left; then disappear before Amena’s explanation. Bubble tail must point to Mitu, not cross Amena’s head.
- **Camera:** no aggressive zoom. Use one cut-in to Mitu’s expression at the audio’s sharpest moment.

#### S31 — “তোর আব্বা মারা গেছে আট বছর”
- **Frame/shot:** close medium on Amena, eye-level with her seated posture; Mitu’s shoulder/hand soft foreground.
- **Action:** Amena first looks at the floor; on the eight-year statement she slowly lifts her gaze to meet Mitu’s. This is one of the first moments she directly asserts her own timeline. Her hands unclasp.
- **Expression:** quiet, not accusatory. Slight brow lift, small steady mouth.
- **Bubble:** selected short line in a custom bubble on frame-right above her shoulder. Avoid a large bubble that makes her look like a lecturer.
- **Camera:** static, allowing the line to land.

#### S32 — Money is not conversation
- **Frame/shot:** over-the-shoulder from behind Mitu to Amena; then a short close-up on Amena’s hands.
- **Composition:** Mitu shoulder foreground-left `x=330`; Amena centre-right `x=1180`; the big room extends behind her with one unused chair at `x=1580`. The empty chair must be visible but not compete with her face.
- **Action:** Amena gestures once toward the room on “মাগরিবের আজানের পর… অন্ধকার নামে”; on “ওই টাকাগুলা কি আমারে জিগায়” she opens her palm toward the empty chair, then lowers it. Her hand does not repeatedly wave.
- **Expression:** years of loneliness finally named; eyes steady, voice quiet. Mitu’s foreground shoulder stiffens, then settles.
- **Bubble:** do not put the entire long speech in a bubble. Use no bubble or a single short phrase only if it remains legible; narration and body acting carry the thought.
- **Environment:** subtle ceiling fan/curtain, but slow; room sounds lived-in yet empty.
- **Camera:** restrained push-in on Amena; do not pan away from her while she speaks.

#### S33 — Mitu leaves without eating
- **Frame/shot:** wide veranda/courtyard master.
- **Composition:** Mitu stands from chair at `x=780`, table with untouched plate/tea `x=1000`, Amena remains seated frame-right `x=1280`. The path to gate runs leftward.
- **Action:** Mitu takes a half-step as if to speak, stops, takes her bag, walks out. She does not throw anything or slam a door. Amena looks after her but does not chase.
- **Physical logic:** Mitu’s chair moves slightly when she rises; table/plate remains still. Her foot path avoids the table leg.
- **Camera:** hold the wide after Mitu exits; leave Amena and the untouched meal in frame for a breath.

### SEQUENCE 09 — Mahbub’s quiet advice

#### S34 — Telling Mahbub
- **Frame/shot:** interior evening medium two-shot.
- **Composition:** Mitu sits frame-left `x=700`, Mahbub frame-right `x=1230`; centre table between. A window grill/cotton curtain and Piu’s toy in background. One warm practical lamp.
- **Action:** Mitu speaks with tight hand gestures, palm turning up, then closes her fingers. Mahbub listens with shoulders relaxed, eyes on her face, not on TV/phone. He puts down any object before replying.
- **Bubble:** if direct dialogue is represented by bubbles, one at a time; Mitu bubble first, Mahbub’s later. Use smaller bubble than S32, with ample head clearance.
- **Camera:** master two-shot, then reverse OTS to Mahbub when he gives the advice.

#### S35 — “আপনার আম্মা একজন মানুষ”
- **Frame/shot:** medium close on Mahbub, eye-level, then Mitu reaction.
- **Acting:** Mahbub does not lecture. He tilts slightly toward Mitu, hands open on knees/table, voice level. On “উনি কী চান” he makes a small open-hand gesture. Mitu looks away and takes the thought in reluctantly.
- **Bubble:** selected core line only if direct speech bubble is needed; tail to Mahbub. No speech bubble may overlap his brow/eyes.
- **Lighting:** warm lamp, soft shadow; avoid moral-lesson spotlight.
- **Continuity:** same evening, same sitting positions, no outfit change.

### SEQUENCE 10 — Rakib’s phone call

#### S36 — “সমাজে মুখ থাকব না”
- **Frame/shot:** alternate medium shots, Mitu at home and Rakib in modest Dhaka room/work corner.
- **Composition A:** Mitu at `x=720`, phone right ear, body facing frame-right. **Composition B:** Rakib at `x=1180`, phone left ear, desk/bag behind him. Keep call eyeline believable; do not use literal split-screen unless both spaces need to be compared simultaneously.
- **Action:** Rakib speaks while looking toward his desk/work, then looks up when Mitu asks about mother. Mitu listens with a still face. Rakib’s hand adjusts phone, free hand rests on desk; avoid random typing while emotionally speaking.
- **Bubble:** Rakib line about sending money may appear on his shot, one bubble upper-left with tail to Rakib. Mitu’s question later appears only on her shot.
- **Audio:** visual cut follows the actual speaker/line, not a fixed A/B rhythm.

#### S37 — The question about the last shared meal
- **Frame/shot:** close-up on Mitu, then cut to Rakib reaction close-up.
- **Composition:** Mitu face `x=900`; eyes slightly narrowed but voice quieter. Rakib face `x=1120`; his background falls into simpler shapes.
- **Action:** Mitu asks when he last sat for lunch with Amena. Rakib’s mouth stops; gaze moves off-phone to desk; he exhales and cannot answer immediately. Keep silence long enough for guilt to register if audio pause exists.
- **Expression:** Mitu is sad, not triumphant; Rakib ashamed, not villainous.
- **Bubble:** no bubble needed on the silent reaction. If bubble text appears for Mitu’s question, it must disappear before Rakib’s silence.
- **Camera:** static reaction close-up, no punch zoom.

#### S38 — Mitu recognises her own part
- **Frame/shot:** medium-wide, Mitu alone after call.
- **Composition:** phone lowered in her hand at `x=800`; home life in soft midground: Piu’s school bag, one toy, unfinished folded clothes. Mitu stands between her duties and the window.
- **Action:** she starts to put phone down, pauses, looks at Piu’s bag, then toward the window. One slow exhale. No tear-wiping cliché.
- **Audio:** “কারণ দোষ তো আমারও…” line.
- **Camera:** static or minimal push; let the line create the change.

---

## ACT V — Karim, Shiuli, and the equal fear of loss

### SEQUENCE 11 — Meeting Karim

#### S39 — Karim on Amena’s veranda
- **Frame/shot:** establishing medium-wide from courtyard toward veranda.
- **Composition:** Karim sits on veranda chair at `x=1210`, feet planted on floor, slightly stooped. Doorway behind him; Amena moves inside deep background briefly. Mitu enters frame-left `x=260` and approaches.
- **Environment:** veranda floor texture, chair wood/metal, door frame, a potted plant; afternoon light. The same house geography as S25–S33.
- **Action:** Karim notices Mitu, straightens too quickly, then settles. He wipes forehead with handkerchief; glasses remain on nose, not suddenly on head. His knee shifts; feet stay grounded.
- **Camera:** slow lateral reveal from doorway to Karim, then hold.

#### S40 — Karim explains his intention
- **Frame/shot:** medium two-shot, eye-level but slightly favouring Mitu’s listening side.
- **Composition:** Mitu frame-left at `x=670`, standing; Karim frame-right `x=1290`, seated. Keep vertical difference natural. Amena exits deeper frame, leaving them private; do not show her listening secretly.
- **Acting:** Karim speaks with modest hesitation, one hand lightly touching knee; on “তোমার আম্মারে আমি খুব সম্মান করি” he looks at Mitu directly. Mitu listens with guarded shoulders and arms loosely held, no hostile crossed-arms caricature.
- **Bubble:** selected phrase “বয়সকালে মানুষের একটা কথা কওয়ার সঙ্গী লাগে।” in a small bubble above Karim’s shoulder if the audio is actual direct line; tail to Karim. His glasses/eyes stay visible.
- **Lip-sync:** character voice only if audio track supports it.

#### S41 — “আনোয়ার ভাইয়ের জায়গা আলাদা”
- **Frame/shot:** medium close on Karim, then visual metaphor insert.
- **Composition:** Karim upper-right; open negative space frame-left. When he says “বটগাছ,” cut to/compose a large old banyan tree in courtyard edge or market lane—not a fantasy giant. The tree’s trunk has real scale and roots; use it as metaphor, then return to Karim.
- **Action:** Karim gives a small, embarrassed smile; one palm opens toward the veranda corner. He does not claim ownership of the house or Anwar’s place.
- **Bubble:** one short bubble containing “আমি শুধু বারান্দার এক কোণায় একটু বইসা থাকতে চাই।” above-left; tail to Karim. Do not cover the tree or his face.
- **Camera:** hold on the tree for a brief beat, then cut back. This is a visual metaphor, not an actual tree growing through the house.
- **Audio:** ensure “বটগাছ” visual aligns exactly with the phrase.

#### S42 — Mitu cannot accept yet
- **Frame/shot:** single medium on Mitu walking along the veranda/courtyard threshold.
- **Composition:** Mitu walks from right to left, eyes ahead but slightly downward; house doorway and Karim recede in depth. Keep her not looking at camera.
- **Action:** she passes a familiar household object and slows; hands remain close to body. Her body language says the words were reasonable but her feeling has not caught up.
- **Transition:** cut on her movement toward lane, maintaining screen direction.

### SEQUENCE 12 — Shiuli and the sewing machine

#### S43 — Meeting Shiuli in the lane
- **Frame/shot:** medium two-shot on market-side lane, background layered.
- **Composition:** Mitu left `x=680`, Shiuli right `x=1220`; both at `feetY=990`. Market shutters, stationery shop sign and distant rickshaw in deep background. Clear walking path between.
- **Action:** Shiuli recognizes Mitu and reaches out gently, taking Mitu’s hand at wrist/hand level. Mitu turns torso toward her; both stop walking before dialogue. Contact shows both hands aligned; no hand clipping.
- **Expression:** Shiuli tentative and tearful; Mitu surprised, brows lift.
- **Bubble:** Shiuli’s opening question can be a small bubble upper-right, tail to her mouth; ensure it does not cover the signboard needed to identify the location.

#### S44 — The sewing machine in the corner
- **Frame/shot:** symbolic interior insert, then Shiuli close-medium.
- **Composition:** sewing machine P06 sits in a quiet corner of her parents’ house, placed on a wooden table; a folded cloth and thread spool beside it. Window light falls on the machine’s metal plate. No person is physically sitting at it in the present.
- **Action:** Shiuli’s hand enters frame and rests near the handwheel without turning it. Her fingers hover, then withdraw. A tiny thread moves only if air/wind is present. The machine is an object of memory, not a supernatural prop.
- **Camera:** slow push toward machine, then cut to Shiuli’s wet eyes. Avoid spotlight/black background.
- **Audio:** align the insert to the mention of the old sewing machine and her mother.

#### S45 — The old machine and the cracked cup
- **Frame/shot:** visual parallel edit: P06 sewing machine detail → flash memory insert P01 crack in Mitu’s mind → two-shot of Mitu and Shiuli.
- **Composition:** use matching diagonal shapes: sewing machine handwheel curve; cup rim/handle curve. The objects are separate locations, do not place them together physically.
- **Action:** Mitu’s face changes when she recalls the cup; her hand closes around Shiuli’s hand more securely. Shiuli looks at Mitu, not at camera.
- **Dialogue bubble:** Mitu’s “ফালাইবো না শিউলি” in one small bubble above Mitu, tail to her. Keep both faces fully clear.
- **Camera:** no split-screen; use match cut by shape and colour.

#### S46 — Equal fear on both sides
- **Frame/shot:** medium two-shot, stillness after the line.
- **Composition:** two women stand side by side but turn slightly toward each other; their linked hands centred below chest level. Background market remains softly active.
- **Action:** Shiuli gives a tiny nod; Mitu returns it. Neither fully smiles. Let shared understanding settle.
- **Audio:** “হারানোর ভয়টা দুই পাশেই সমান।” Give the final phrase a clean visual hold; do not add explanatory title text.

---

## ACT VI — The wedding she missed

### SEQUENCE 13 — The blue sari request

#### S47 — Mother’s call the night before
- **Frame/shot:** night medium on Amena in bedroom/veranda; intercut Mitu answering at home only as audio dictates.
- **Composition A:** Amena seated beside folded P04 blue sari on bed/cot `x=1220`; phone at ear; pallu folded loosely. A warm bulb lights fabric texture; blue colour remains muted.
- **Action:** Amena lifts one sari edge and studies its pleats while asking Mitu to come early. Her expression is hopeful and slightly shy; she is asking for help, not demanding attendance.
- **Composition B:** Mitu at home `x=720`, phone to ear, gaze down; her throat/neck muscles tense before answering “দেখি আম্মা.”
- **Bubble:** Amena’s short request can appear once above her shoulder; Mitu reply bubble optional and brief. Do not cover blue sari; fabric is the key prop.
- **Audio:** actual pause after “দেখি” must be respected.

#### S48 — Mitu before Anwar’s photo
- **Frame/shot:** medium-wide, Mitu’s home, late morning of wedding day.
- **Composition:** Mitu seated on floor/chair before P03’s older photograph or a separate Anwar photo displayed in her home; photo at upper-left `x=430,y=280`, Mitu lower-right `x=1160`. Keep the frame physically in her home, not confusing it with Amena’s later wall position.
- **Action:** Mitu looks at the photograph, one hand resting on knee, other hand holding phone. She almost stands, then remains seated. Her eyes move from photo to empty space beside it, as if imagining Anwar’s reaction.
- **Expression:** grief and loyalty tangled with fear; avoid depicting Anwar’s portrait speaking or moving.
- **Audio:** “আমি যদি আম্মার বিয়েতে যাই…”
- **Camera:** locked; no camera-facing stare.

#### S49 — Rakib does not come
- **Frame/shot:** split by a motivated phone insert / one short Rakib phone medium.
- **Composition:** Rakib in Dhaka work corner, bag/desk, phone at ear; frame-left window reveals dense but indistinct city texture, no stock skyline. His shoulders are turned away from camera.
- **Action:** he sends his congratulation by phone, then returns to work. A half-second glance at calendar/bag suggests work pressure but not excuse-making montage.
- **Audio:** Rakib’s phone congratulations. No fake lip-sync if narrator voice only.

#### S50 — The wedding photograph
- **Frame/shot:** insert close-up of printed photograph in Mitu’s hand or on phone; then still close view of Amena in the photo.
- **Composition:** photo fills centre `x=460–1460`; Amena in P04 blue sari, sitting beside Karim. Her pallu is slightly disordered at shoulder/pleat, not grotesquely messy. Karim sits respectfully with a small gap; hands visible and calm.
- **Action:** no animation inside the photograph. Mitu’s thumb presses the photo edge; her thumb stops near the disordered pallu. Hold on Amena’s not-smiling expression.
- **Audio:** “ছবিতে আম্মারে একদমই হাসতে দেখা গেল না।”
- **Graphic:** no caption overlay; the photograph itself carries the information.
- **Continuity:** exact same blue sari design as P47 and later final sequence.

### SEQUENCE 14 — Distance after the marriage

#### S51 — Karim moves into Amena’s home
- **Frame/shot:** courtyard wide, late afternoon.
- **Composition:** Karim carries one modest bag/box from gate to veranda; Amena helps from doorway. Their paths do not intersect unnaturally. The old house layout remains unchanged.
- **Action:** Karim sets the bag down near a designated corner, asks with a glance where to put it; Amena gestures to a small clear area. He leaves P03 photo wall and P01 shelf untouched. This visually shows he is not displacing Anwar’s memory.
- **Camera:** gentle pan following bag, then settle; no grand newlywed montage.

#### S52 — Mitu’s silence
- **Frame/shot:** restrained passage-of-time sequence, Mitu’s phone/house in foreground, Amena’s house at distance.
- **Composition:** Mitu at home looks at an incoming/old call contact on phone; cut to Amena’s veranda with evening light, then back to Mitu setting phone down. No readable text required.
- **Action:** no one calls; Mitu avoids contact. At Amena’s home, Karim places two cups on a small table and leaves one untouched while waiting; do not imply that Amena is unhappy all day—just show the distance.
- **Audio:** “মাঝখানে কিছুদিন আমি কোনো যোগাযোগ করলাম না।”
- **Camera:** two quiet cuts, not an overlong empty montage.

---

## ACT VII — Piu’s question opens the door

### SEQUENCE 15 — A child’s clear question

#### S53 — Piu notices Nanu is absent
- **Frame/shot:** afternoon living-room medium two-shot.
- **Composition:** Piu at `x=580`, standing beside low table/toy; Mitu at `x=1120`, sitting and folding laundry or doing a household task. Piu’s eyeline reaches Mitu’s face naturally.
- **Action:** Piu asks without dramatic preparation. She stops playing, looks up, tilts head slightly. Mitu’s hand keeps folding one cloth for a second, then stops.
- **Environment:** Mitu’s home, Piu’s school bag/toy visible; ordinary lived-in details, not clutter.
- **Bubble:** Piu’s question may appear in a small light-ivory speech tag above/left of Piu; pointer to her. Place it clear of her hair and Mitu’s face.
- **Lip-sync:** only if Piu has a distinct character voice track.

#### S54 — “নতুন সংসার হইলে কি পুরোনো মানুষদের…”
- **Frame/shot:** close-medium on Piu, followed by Mitu reaction close-up.
- **Composition:** Piu frame-left/centre, eyes up; Mitu soft foreground-right. Cut to Mitu’s eyes and hand with folded cloth.
- **Action:** Piu asks, then stays still, genuinely curious. Mitu’s face changes before she answers; her eyebrows soften and lips part slightly. She does not immediately cry.
- **Bubble:** show one Piu bubble at a time, short phrase only; remove before Mitu reaction shot. No second bubble simultaneously.
- **Camera:** hold on Mitu reaction for the narrator’s “বুকে তীরের মতো” line; use no literal arrow/heart effect.

#### S55 — Mitu decides to go
- **Frame/shot:** medium-wide, morning preparation.
- **Composition:** Mitu gathers Piu’s small bag and her own keys near doorway; Piu stands beside her. Open door frames a slice of daylight and lane.
- **Action:** Mitu checks Piu’s sandal/strap, takes her hand, then steps out. Piu follows with small natural stride. Mitu’s body movement is decisive but not rushed.
- **Camera:** short tracking from interior to threshold; foreground door frame gives depth. End when both cross the threshold, not midway.
- **Audio:** “পরদিন সকালেই পিউরে নিয়া…”

---

## ACT VIII — Old cup, new cup, and a house with room for both

### SEQUENCE 16 — Returning to Amena’s home

#### S56 — Arrival at the veranda
- **Frame/shot:** establishing wide, morning, same house geography as prior courtyard scenes.
- **Composition:** gate foreground-left `x=160`; Mitu and Piu enter from left, walk toward veranda centre. Amena visible inside/near doorway at `x=1340`; P03 photo wall is just visible deeper inside.
- **Action:** Mitu slows at the veranda step; Piu moves slightly ahead but stops at the threshold, waiting for Mitu. Amena notices them and rises from chair, weight shift then first step.
- **Camera:** small pan to follow arrival; keep the house architecture stable across shots.
- **Environment:** morning light, leaf movement, a small bird in far background only if subtle. The house feels familiar, not redesigned for a new act.

#### S57 — The photo is still there
- **Frame/shot:** Mitu POV-like medium insert of P03 and shelf.
- **Composition:** Anwar’s framed photo on wall at the established position; shelf below holds P01 old cracked cup at left, P05 new blue cup at right, visible separation of at least one cup-width. Both cups have distinct silhouettes.
- **Action:** camera discovers photo first, then gently tilts down to cups. No magical spotlight; natural morning light touches both objects.
- **Continuity:** P01 crack remains visible and same orientation; P05 blue cup is new and cleaner; neither cup overlaps the other.
- **Audio:** “আব্বার ছবিটা আগের জায়গাতেই… নিচের তাকে…”

#### S58 — Amena welcomes them
- **Frame/shot:** medium three-shot.
- **Composition:** Amena centre-right `x=1270`, Mitu centre-left `x=760`, Piu foreground-middle `x=1020` but not blocking mother/daughter. Piu’s head height below adult elbow/waist level as age-appropriate.
- **Action:** Amena advances two small steps, bends slightly and lifts Piu into a hug only after Piu reaches toward her. Mitu remains a half-step back at first. Amena’s free hand touches Mitu’s arm briefly, without complaint. Piu’s legs settle naturally against Amena’s hip.
- **Expression:** Amena’s face warms; Mitu’s guarded look begins to soften; Piu is comfortable and affectionate.
- **Camera:** medium shot; no excessive zoom.

#### S59 — Tea is served
- **Frame/shot:** medium two-shot at veranda table.
- **Composition:** Mitu seated at `x=730`, Amena at `x=1260`; Piu between or at side on low stool `x=1020`. Table `x=980`, tea service P11. Wall photo/shelf can remain visible in depth but not compete.
- **Action:** Amena places cup on table within Mitu’s reach, not into her hand abruptly. Mitu receives cup by handle after it lands. Piu sits and swings feet once, then rests them.
- **Audio:** Mitu asks about the old cup.
- **Bubble:** Mitu’s short question may be one bubble above her side; tail points to Mitu. The cup shelf remains unobstructed.

#### S60 — “ওইটা তোর আব্বার কাপ”
- **Frame/shot:** over-the-shoulder from Mitu to Amena; insert P01.
- **Composition:** Amena frame-right, shelf behind her shoulder; P01 on left side of shelf. Mitu foreground-left. Keep photo above cup in same vertical relationship.
- **Action:** Amena glances toward shelf, then answers plainly. Her hand may gesture toward P01 but does not pick it up. Her face has no shame about preserving it.
- **Bubble:** small bubble above Amena, tail to her; text only “ওইটা তোর আব্বার কাপ।” Ensure bubble does not cover photo or cup.
- **Continuity:** P01 remains on shelf throughout sequence; never transfer it into current tea service.

#### S61 — The new blue cup joke
- **Frame/shot:** insert P05, then close-medium on Amena and Mitu.
- **Composition:** P05 occupies lower-right foreground; Mitu’s eyes in soft background look toward it. Amena slightly frame-right smiles shyly.
- **Action:** Amena points with one finger/thumb toward P05; on mention of Karim’s diabetes she makes a small amused head tilt. Mitu notices, looks at Amena’s face, and begins to smile. Avoid broad comedy grimaces.
- **Bubble:** Amena’s punchline about too much sugar can appear in one bubble above her, tail to Amena. Use short exact phrase; no giant comic text.
- **Reaction:** Mitu laughs after Amena’s line; her shoulders loosen and she leans back slightly. Piu watches them, then smiles because they are laughing.
- **Sound:** very subtle cup/table contact only.

### SEQUENCE 17 — Karim arrives with Piu’s doll

#### S62 — The forgotten green chilies
- **Frame/shot:** exterior-to-interior medium-wide, late afternoon/evening.
- **Composition:** Karim enters gate from left carrying a modest market bag in right hand and P07 doll tucked securely in left/upper grip. He sets bag down on table/counter at `x=1180`; Amena visible from kitchen doorway frame-right `x=1540`.
- **Action:** Karim enters with purposeful small steps, puts bag down before speaking, checks his hand for the doll, then offers it to Piu. Do not have the doll float or appear after the bag is placed.
- **Expression:** Karim’s face shows tired pleasantness; Amena calls out from kitchen with mock annoyance.
- **Camera:** follow his entrance with a short pan, settle on the family space.

#### S63 — Domestic teasing
- **Frame/shot:** medium two-shot across kitchen doorway.
- **Composition:** Amena frame-right in doorway with kitchen counter behind; Karim frame-left near table. Piu between them but clear of line of sight; Mitu seated farther back, watching.
- **Action:** Amena asks about green chilies; Karim scratches head once, looks toward bag as if checking, then admits he forgot. Amena makes a single small hand gesture toward bag; Karim gives a sheepish half-smile. Piu examines doll in foreground but does not dominate.
- **Bubble:** one bubble for Amena’s “কাঁচা মরিচ আনতে কইছিলাম…” then one bubble for Karim’s reply after the first disappears. Tail points to actual speaker. Do not show two bubbles simultaneously.
- **Acting:** this is gentle familiar teasing, not marital conflict. The old rhythm between Anwar and Amena is recalled by Mitu’s amused reaction.
- **Camera:** medium alternating coverage; hold Mitu reaction for the line about Amena’s old smile returning.

#### S64 — Mitu sees the old rhythm
- **Frame/shot:** Mitu reaction close-up with family in soft layered background.
- **Composition:** Mitu foreground-left; Amena and Karim small but readable in deep plane, still interacting. Piu sits with doll lower-right.
- **Action:** Mitu smiles quietly, looks from Amena to Karim, then down at her cup. A memory-like micro-expression appears, but no ghost overlay or flashback duplicate.
- **Audio:** “আম্মার হাসিটা আগের মতোই আছে, শুধু মানুষটা পাশে বদলাইছে।”
- **Camera:** very gentle push, then hold; this is a realization, not a climax yet.

---

## ACT IX — Anwar’s death anniversary: memory can remain

### SEQUENCE 18 — Karim makes space for memory

#### S65 — Garland in front of Anwar’s photo
- **Frame/shot:** morning establishing interior, quiet and respectful.
- **Composition:** P03 photo upper-centre; P08 garland arranged below/around frame, not blocking Anwar’s face. Amena stands/works nearby at `x=1220`; Karim sits outside in courtyard visible through doorway at `x=430`.
- **Action:** Amena finishes placing flowers, adjusts one strand, steps back. Karim notices Mitu arriving and stands slowly. He does not intrude.
- **Lighting:** soft morning daylight; muted natural tone, gentle flower highlights; no dramatic black vignette.
- **Audio:** month later, death anniversary morning.

#### S66 — Karim steps away
- **Frame/shot:** medium on Karim and Mitu at courtyard edge.
- **Composition:** Mitu enters frame-left; Karim frame-right near gate. He gestures subtly toward the interior, leaving an open path. Photo room visible through doorway.
- **Action:** Karim tells her to go inside and talk mother-daughter. He picks up a small shop bag/keys and walks out along established path. His feet plant, no sudden fade/teleport.
- **Bubble:** one quiet short bubble above Karim if dialogue is visually represented. Tail points to Karim; bubble stays out of the doorway, keeping photo visible.
- **Character direction:** Karim’s kindness is demonstrated through giving privacy, not a hero pose.
- **Camera:** hold on him leaving, then pan/track gently back to Amena’s doorway as Mitu enters.

#### S67 — Mother and daughter sit before the photo
- **Frame/shot:** medium two-shot, profile.
- **Composition:** Amena sits frame-right `x=1220`; Mitu sits frame-left `x=750`; P03 in background above and between them. The old chair/small stool remains in established location.
- **Action:** Mitu sits beside Amena, not opposite like an interview. Amena looks at photo first, then begins talking. Her hands rest on lap; Mitu’s hands are clasped, listening.
- **Camera:** static; avoid close-up immediately. Allow both characters and photo to share emotional space.

#### S68 — The sweet tea memory
- **Frame/shot:** close-up on Amena’s eyes/mouth, then visual insert of old morning tea memory.
- **Composition:** Amena face 3/4 at `x=1080`; photo soft behind. Memory insert: younger Anwar at same kitchen table, holding an everyday cup (not P01 unless shot logic says the same cup; if using P01, keep crack absent only if it predates the crack—safer use an ordinary unheroed cup distinct from P01). Amena stands opposite, younger version.
- **Action:** in memory, Anwar tastes overly sweet tea, gives a small grin and lifts brows; Amena’s younger self rolls eyes affectionately. Return to present Amena wiping eye with sari pallu.
- **Audio:** exact remembered line about sugar being too much.
- **Expression:** smile and grief coexist; do not have her collapse into sobbing.
- **Bubble:** for memory line, one small bubble above Anwar if the audio uses character dialogue; in single narrator TTS use no lip-sync, bubble optional.
- **Continuity:** do not accidentally replace P01 or P05 with memory cup; this is a separate tea glass/cup or clearly established old cup version.

#### S69 — They smile through the memory
- **Frame/shot:** medium two-shot.
- **Composition:** both women in same frame, photo above. Mitu slightly turns toward Amena; Amena looks down as she wipes tears.
- **Action:** Mitu gives a soft laugh first, then Amena responds with a tiny laugh while wiping her eye. Their shoulders relax for the first time together.
- **Camera:** hold, no push-in. Their shared laughter is the visual event.
- **Audio:** “আমরাও একটু হাসলাম।”

#### S70 — Karim brings food and arranges milad
- **Frame/shot:** doorway medium, then insert of food packet.
- **Composition:** Karim re-enters from courtyard carrying simple hotel food parcel; table lower-centre. Amena sits frame-right, Mitu frame-left. P03 visible in background. Karim places food beside Amena within reach, not in front of photo.
- **Action:** Karim sets packet down, checks that Amena sees it, invites both to eat. He turns slightly toward door on mention of mosque/milad, then leaves with keys. He does not occupy Anwar’s chair or block the photo.
- **Dialogue bubble:** one modest bubble for “কিছু খাইয়া নাও” or the key invitation; only if audio contains distinct character dialogue. Tail to Karim.
- **SFX:** parcel rustle very low.
- **Audio:** mention of Asr prayer and milad for Anwar. If an actual mosque/prayer call is used, ensure respectful ambient treatment and do not overlay it loudly on narration.

#### S71 — Mitu understands the space Karim keeps
- **Frame/shot:** Mitu medium close-up, eye-line to Karim’s exit path, then back to Amena/photo.
- **Composition:** Mitu foreground-left; doorway deep-right; P03/photo frame still visible in background. Keep Karim offscreen after leaving; his absence is intentional.
- **Action:** Mitu watches the empty doorway for a beat, then looks at her mother and Anwar’s photo. Her face releases tension. She does not nod like a moral lesson; a small exhale and softened jaw are enough.
- **Audio:** “আব্বার স্মৃতি আগলে রাখার জন্য আম্মারে অন্ধকারে একা থাকতে হইবো না…”
- **Camera:** subtle push-in toward Mitu, ending before close-up becomes too tight.

---

## ACT X — A repaired frame, an adjusted sari, and another chair

### SEQUENCE 19 — Repairing the photograph

#### S72 — Going to the market together
- **Frame/shot:** exterior wide tracking, late afternoon.
- **Composition:** Mitu and Amena walk side by side along bazaar lane; Mitu left `x=650`, Amena right `x=1130`; market shops/vegetable stands in midground, rickshaw/van far plane. The frame shop/stationery/photoframe shop is ahead at `x=1480`.
- **Action:** Mitu adjusts walking pace to Amena’s; Amena glances at shops. Their hands are not held yet; the closeness is shown by matched pace. Footfalls planted, body sway and stride length consistent with each character’s age.
- **Camera:** lateral tracking at walking speed; foreground poles/shop edges pass with correct parallax, not detached floating planes.
- **Audio:** “বিকেলে আম্মারে নিয়া বাজারে গেলাম।”

#### S73 — The damaged old frame
- **Frame/shot:** insert close-up at photoframe shop counter.
- **Composition:** old P03 frame corner with broken/damaged edge on counter; photo safely removed or protected. New wood frame samples sit nearby in different sizes. Shopkeeper’s hands only if needed.
- **Action:** Mitu points to matching size; shopkeeper measures, places photo into frame. Amena watches the image, fingertips resting near the counter edge. Do not show a different photo or face.
- **Texture:** wood grain and frame glass highlight; paper/photo edge visible. Bengali handwritten shop note only if legible and purposeful.
- **Audio:** frame was broken; they bought and reframed it.
- **Camera:** locked insert, then reaction two-shot.

#### S74 — “দ্যাখ, তোর আব্বারে এখন কী সুন্দর দেখা যাইতেছে”
- **Frame/shot:** medium two-shot outside shop.
- **Composition:** Amena holds framed photo against her torso at `x=1180`; Mitu beside her at `x=730`, slightly leaning in to see. Frame centre at `y=560–820`, faces unobstructed above it.
- **Action:** Amena runs fingers gently over glass/frame edge; she tilts frame just enough to catch light, then angles it toward Mitu. Mitu nods and smiles gently. Their eyelines go to photo, then each other.
- **Bubble:** Amena’s line can appear in small bubble upper-right above her shoulder, tail to Amena; but do not cover the photo. If no good negative space exists, omit bubble.
- **Lighting:** warm late-afternoon sun, soft glass reflection; do not obscure Anwar’s face with glare.

#### S75 — Bringing the new frame home
- **Frame/shot:** interior medium-wide, same wall as before.
- **Composition:** Amena stands frame-right on a stable low stool only if needed; Mitu frame-left steadies frame. P03 in new frame is mounted at the same original wall coordinates. P01 shelf remains directly below, P05 beside it.
- **Action:** Mitu holds both sides of frame while Amena checks level; they align the top edge, Mitu releases only when secure. Show nail/hook contact logically. No frame floating into wall.
- **Physical safety/logic:** if standing on stool, stool feet stay planted, Amena’s body balances, Mitu supports the frame, no impossible reach. Prefer a safe low mounting height that does not require climbing.
- **Camera:** medium master; cut to insert only after the frame is hung.

### SEQUENCE 20 — The sari pleat that was missed

#### S76 — Amena in the same blue sari
- **Frame/shot:** medium two-shot, golden evening light inside veranda/living area.
- **Composition:** Amena stands centre-right `x=1210`, P04 blue sari visible; Mitu stands left `x=740`. P03 new frame above shelf behind them; old and new cups remain below it. Keep sari border and shoulder pallu readable.
- **Action:** Mitu looks at the sari, then at her mother’s face. She begins apology with a slight downward gaze and a hand held near her chest. Amena listens without interrupting.
- **Audio:** Mitu says she could not fix the sari pleats on wedding day.
- **Bubble:** one small bubble over Mitu upper-left; tail to Mitu. Do not obscure Mitu’s face or Amena’s blue sari.
- **Continuity:** P04 must be same fabric and border seen in wedding photograph; now neatly worn except one pallu/pleat that Mitu will correct.

#### S77 — “তখন পারিস নাই, এখন তো পারিস”
- **Frame/shot:** close two-shot at face/shoulder level.
- **Composition:** Amena at `x=1170`, Mitu at `x=760`; faces occupy upper half, hands and sari edge lower-middle.
- **Action:** Amena places one palm gently on Mitu’s cheek, hand approaches slowly, fingers curve naturally, thumb rests near cheekbone—not across mouth or eye. Mitu leans into the touch after contact. Amena smiles with eyes.
- **Bubble:** Amena’s short line in a compact bubble above her right shoulder if needed; tail to Amena. Keep clear of the cheek-touch gesture.
- **Camera:** very slow push-in for warmth, not a melodramatic snap zoom.

#### S78 — Mitu fixes the pallu
- **Frame/shot:** hand/cloth insert, then medium close-up.
- **Composition:** Mitu stands slightly to Amena’s side, both turned 3/4; sari pallu crosses Amena’s shoulder. Hands stay within frame `x=650–1280,y=450–900`.
- **Action sequence:** Mitu lifts the pallu edge with one hand, smooths a fold with the other, checks border alignment, then releases. Amena stays still but breathes and lightly steadies Mitu’s wrist. Cloth follows hand movement with delayed soft settling; no stiff paper-like fabric.
- **Contact:** fingers pinch only the cloth, not Amena’s skin; folds follow gravity; sari pattern does not slide independently.
- **Camera:** close insert for the handwork, then cut to Amena’s relaxed face.
- **Audio:** exact apology and mother’s answer.

#### S79 — Tea invitation and the old cup joke
- **Frame/shot:** medium two-shot at the shelf/table.
- **Composition:** P01 old cup remains on shelf left; P05 new blue cup sits on table/right. Mitu frame-left, Amena frame-right. Their eye-lines briefly travel to the cups.
- **Action:** Amena asks whether Mitu wants tea; Mitu wipes one eye with fingertip and smiles; she glances toward P01 and jokes not to use Abba’s cup. Amena laughs. Their body posture opens; shoulders relax.
- **Bubble:** If showing Mitu’s short joke, put one small bubble upper-left with tail to Mitu. Amena’s laughter needs no bubble. Do not put both bubbles together.
- **Continuity:** P01 stays on shelf. P05 is the cup assigned to Mitu. Tea is poured into P05 only after the line. P01 is never picked up.

#### S80 — The new cup in Mitu’s hands
- **Frame/shot:** insert on Amena placing P05 into Mitu’s hands, then medium two-shot.
- **Composition:** P05 at centre-lower frame; Amena’s hands enter from right, Mitu’s hands from left. Cup handle points toward Mitu’s grip hand; no hand intersection.
- **Action:** Amena offers the cup; Mitu receives by handle and supports body/base if needed. Mitu does not grab it before Amena releases. Steam rises subtly, cup weight settles into hands. Old P01 visible on shelf in background.
- **Sound:** light ceramic contact, low.
- **Camera:** keep both sets of hands visible until transfer completes; cut only after a stable grip.

#### S81 — The family shares tea
- **Frame/shot:** medium-wide three-shot with Piu included if she is present in the script’s scene continuity; do not invent her absence/presence against the line. Use the already established Piu-in-home continuity from the return sequence.
- **Composition:** Mitu and Amena seated across/near a small table, Piu at side; P03 above shelf, P01 and P05 below. Karim may be offscreen unless the audio or blocking requires him in the room.
- **Action:** Mitu drinks from P05; Amena watches; their eyes briefly meet. Piu’s presence gives domestic life but should not distract from the mother-daughter reconnection.
- **Camera:** hold long enough for the simple shared tea action to register.

### SEQUENCE 21 — The final chair

#### S82 — Evening settles over the house
- **Frame/shot:** wide interior master, late dusk.
- **Composition:** family living/veranda space in three planes. Mitu sits frame-left with P05; Amena sits centre-right; P03 photo above shelf. P01 old cup on shelf left; P05/new cup in Mitu’s hands. An empty chair sits beside Amena, angled slightly inward—not a throne, not a symbolic glowing object.
- **Lighting:** cool dusk entering from outside, warm practical lamp illuminating people and photo. Shadow direction consistent; photo face remains readable.
- **Action:** tea steam rises; Amena shifts comfortably in chair; Mitu’s gaze moves from photo to mother; background curtain moves slightly. No one stares into camera.
- **Camera:** slow, almost imperceptible dolly/push that ends before becoming sentimental.

#### S83 — Anwar remains in the photograph
- **Frame/shot:** close insert of P03, then return to Mitu’s profile.
- **Composition:** Anwar’s framed image at upper-middle; glass reflection controlled; P01 below in shelf foreground. Mitu’s profile in right third, gaze to photo.
- **Action:** no animation inside photograph. Mitu looks at the photo with acceptance; her eyes soften. In the background Amena is seen out of focus but clearly alive and at ease, not frozen beside the memory.
- **Audio:** “আমার আব্বা ছবির ভেতরে আগের মতোই আছেন…”
- **Camera:** gentle focus-like emphasis through scale/crop, not actual blur if implementation cannot keep it stable.

#### S84 — The empty chair beside Amena
- **Frame/shot:** final composed wide, 1920×1080.
- **Composition map:**
  - Anwar’s photo P03: wall upper-left/upper-mid, centre around `(850, 300)`.
  - Old cracked cup P01: shelf below photo, centre around `(790, 710)`, crack side visible.
  - Amena: seated centre-right around `(1230, 780)`, blue sari, relaxed posture.
  - Mitu: seated/standing close to Amena at `(650, 800)`, holding P05 new blue cup.
  - Empty chair: beside Amena, slightly angled inward, centre around `(1570, 800)`, with believable floor contact and scale.
  - Background: veranda/window opening at far-right; evening sky cool; warm lamp creates a small lived-in light pool.
- **Action:** on “আমার একা মায়ের পাশে শুধু আরেকটা চেয়ার রাখা হইছে,” let Amena naturally glance toward Mitu or tea; Mitu stays present, not posing. The empty chair is visible as an ordinary chair with a place in the room. Camera holds; no chair glow, no ghost, no literal empty silhouette.
- **Final motion:** steam from P05 rises and diffuses; curtain edge moves a little; a subtle breath moves Amena’s shoulder. No unnecessary movement from Mitu. End after the line’s emotional tail, then cut/fade only if the final audio tail supports it.
- **Final text:** no extra moral caption by default. The image and last line are the moral. If an end card is needed, place it after the full audio ends, never over the final sentence.

---

# 7. Master continuity map

## 7.1 Locations and screen geography

| Location | Established orientation | Must remain consistent |
|---|---|---|
| Mitu kitchen | sink/counter left-mid; grilled window right; shelf/cabinet upper-right | S01–S08; P01 is stored on the same shelf |
| Amena courtyard/veranda | gate/approach left; veranda/door right; courtyard centre | S05B, S20, S25–S33, S39–S42, S56 onward |
| Amena photo wall | photo above shelf; P01/P05 shelf below | S57–S61, S65–S71, S75–S84 |
| Anwar grocery | counter mid-right; entrance left; shelf behind | S09–S12, S18 |
| Hospital corridor | corridor depth left-to-right; bench on right | S15–S17 |
| Mitu living room | Mitu usually left, Mahbub right in dialogue; Piu lower/child-scale | S34–S38, S53–S55 |
| Karim stationery shop/market | signboard and counter maintain direction | S39–S50, S72–S74 |
| Shiuli family home | sewing machine remains in a specific corner | S44–S45 |

## 7.2 Wardrobe continuity by story time

| Character | Story segment | Wardrobe lock |
|---|---|---|
| Mitu | Present hook and phone call | muted teal/cream cotton home outfit + rust accent |
| Mitu | Childhood memories | younger design, simpler bright-but-muted child clothes; silhouette still recognisable |
| Mitu | Wedding farewell memory | modest wedding-day outfit, distinct from present-day wardrobe |
| Mitu | Present courtyard/phone scenes | same present-day outfit through contiguous day; change only across time jump |
| Amena | Widow years, courtyard, phone/rain | muted leaf-green/cream sari, aged grey bun |
| Amena | New wedding | P04 deep muted blue sari; pallu/pleat slightly untidy in the photograph |
| Amena | Anniversary day | everyday sari suitable for the memorial; P04 may reappear only if script/continuity time indicates special occasion |
| Amena | Final apology/pleat scene | exact same P04 blue sari, now worn neatly after Mitu fixes the pallu |
| Karim | All scenes | same pale ivory/soft teal clothing unless market/time jump justifies change; glasses always same design |
| Piu | Return visit | same mustard/cream outfit through contiguous sequence; doll appears only after Karim gifts it |

## 7.3 Emotional continuity map

- **Mitu:** denial/avoidance → anger/confusion → defensive certainty → guilt → reluctant listening → shared recognition with Shiuli → avoidance → Piu’s question → return → warmth → acceptance.
- **Amena:** quiet care → hidden loneliness → vulnerable proposal → hurt but firm self-expression → shy hope → sadness at absent daughter → renewed affection → grief remembered without being trapped → comfortable companionship.
- **Karim:** nervous respect → humility → gives space at memorial → gentle domestic presence. Never show him competing with Anwar.
- **Shiuli:** acceptance of father’s happiness + fear of mother’s object being discarded → validation of shared grief.
- **Piu:** simple curiosity; she is not a miniature adult giving a formal lecture.

## 7.4 Prop state by sequence

| Sequence | P01 cracked cup | P02 glasses | P03 photo | P04 blue sari | P05 blue cup | P06 sewing machine | P07 doll | P08 garland |
|---|---|---|---|---|---|---|---|---|
| S01–S08 | Mitu kitchen shelf/hand | absent | may be in Mitu home only in S48 | absent | absent | absent | absent | absent |
| S09–S17 | absent | hospital bag/hand | photo may appear in memory only | absent | absent | absent | absent | absent |
| S18–S24 | Amena home shelf may be implied, do not feature unless needed | stored | wall photo | absent | absent | absent | absent | absent |
| S25–S42 | same shelf at Amena home, offscreen unless motivated | absent | same wall place | absent | absent | absent | absent | absent |
| S43–S46 | remembered visually via match cut only | absent | absent | absent | absent | at Shiuli’s parental home corner | absent | absent |
| S47–S50 | unchanged at Amena’s home | absent | separate Mitu home photo in S48; wedding photo in S50 | new sari in use/photo | absent | absent | absent | absent |
| S51–S56 | unchanged | absent | unchanged | wedding-day use | absent | remains at original corner | absent | absent |
| S57–S64 | shelf left | absent | same wall | may be on Amena only if time supports | shelf right | absent | Karim brings in S62 | absent |
| S65–S71 | shelf position unchanged | absent | memorial focus | everyday wardrobe unless specified | shelf right | absent | in Piu’s possession | below/near photo |
| S72–S75 | shelf stays below wall | absent | old frame → new frame | absent | shelf right | absent | may be with Piu | removed after memorial day if appropriate |
| S76–S84 | old cup untouched on shelf | absent | new frame on same wall | same blue sari final | Mitu’s tea cup | absent | offscreen unless story wants it in domestic background | memorial flowers no longer focal |

---

# 8. Remotion implementation guidance

## 8.1 Suggested component layers

Keep project architecture reusable, but author shot-specific blocking and acting. Do not generate each scene from a generic template with only background/character names swapped.

```text
src/
  characters/
    MituRig.tsx
    AmenaRig.tsx
    AnwarRig.tsx
    RakibRig.tsx
    MahbubRig.tsx
    PiuRig.tsx
    KarimRig.tsx
    ShiuliRig.tsx
    FaceController.tsx
    GestureLibrary.tsx
    WalkCycle.tsx
  props/
    AnwarCup.tsx
    AnwarGlasses.tsx
    PhotoFrame.tsx
    BlueSari.tsx
    BlueCup.tsx
    SewingMachine.tsx
    Doll.tsx
    Garland.tsx
  environments/
    MituKitchen.tsx
    AmenaHouse.tsx
    GroceryShop.tsx
    StationeryShop.tsx
    HospitalCorridor.tsx
    MituLivingRoom.tsx
    MarketLane.tsx
  camera/
    CameraRig.tsx
    ParallaxLayers.tsx
  graphics/
    OriginalSpeechBubble.tsx
    BengaliTypography.tsx
  audio/
    AudioCueMap.ts
    AudioDrivenTimeline.tsx
  scenes/
    Scene01_Hook.tsx
    ...
    Scene21_FinalChair.tsx
```

## 8.2 Animation implementation rules

- Use `useCurrentFrame()` and `useVideoConfig()` with 24 FPS master. All animations must be deterministic and render identically on repeated renders.
- Separate global audio time from scene-local frame time. Do not reset the narration timeline when a new scene starts.
- Use frame-based interpolation with clamped ranges; no browser timers, random values or runtime-dependent animation.
- Build hand-object interactions as explicit state/action sequences: approach, contact, grip, move, release, settle.
- For walking, define stance/swing phases, keep planted foot position stable, add body weight shift, coordinated arms and natural stop/turn poses. Do not translate a character horizontally while leaving feet cycling in place.
- For sitting/standing, create anticipation and weight transfer; chair surface and pelvis must align. Show chair compression only if part of the rig system.
- Keep facial rigs consistent across front/3/4/profile. Eye gaze must be independently controllable from head rotation.
- Mouth shapes only follow actual speaker audio. Single narrator over reenactment is not an excuse to flap every visible mouth.
- Use texture patterns sparingly and at a scale that does not shimmer at 1080p/24FPS. Check thin lines for aliasing/moiré.
- Camera parallax must preserve object attachment. Door frame, wall, shelf and photo should not drift at unrelated speeds if they belong to the same plane.
- Build the photo wall and shelf as a single coordinate-locked set module. P03, P01 and P05 positions must persist between shots.

## 8.3 Audio-first timeline data

The agent should maintain a single mapping file for all panels. Example shape only; actual times must be populated from the supplied audio:

```ts
export const SHOT_AUDIO_MAP = [
  {
    shotId: 'S01',
    anchorText: 'আমি নিজের আম্মার দ্বিতীয় বিয়েতে যাইনি।',
    audioStartSec: null, // populate from waveform/transcript alignment
    audioEndSec: null,
    visual: 'Mitu washes Anwar’s cracked cup in her kitchen',
    lipSyncMode: 'none',
  },
  // ... continue for every shot
] as const;
```

Do not leave `null` values in a final render configuration. They are placeholders until the actual audio is analyzed. If a cue does not match the audio exactly, update the mapping to the spoken version and keep the original script reference in metadata.

## 8.4 Dialogue bubble rendering

- Render bubble as a vector group so pointer, fill and text scale together.
- Anchor bubble to speaker’s head/upper torso in scene coordinates, but compute final placement after composition to avoid face/hand/prop collisions.
- Measure actual Bengali text width; do not rely on fixed width if it causes clipping.
- Keep line count to 1–2 where possible. Text wrapping must not split a Bengali conjunct awkwardly.
- Bubble entrance should be subtle and quick, not bouncy toy-like. It may appear over a few frames from a slight scale/opacity change; no repetitive pop for every spoken line.
- Bubble disappears at the end of the actual utterance, not at a fixed arbitrary duration.

---

# 9. Audio and acting cue matrix

| Audio content type | Visual rule | Lip-sync | Bubble rule |
|---|---|---|---|
| Narrator describes memory | show the remembered action/object; characters act silently | none | none |
| Narrator quotes a character in one continuous TTS voice | reenact the character’s expression and gesture; do not pretend narrator is character voice | none | optional short visual quote tag only on key lines |
| Distinct character dialogue track | show speaker, listener reaction and correct eyeline | actual speaker only | optional, one bubble at a time |
| Emotional narration about object | insert close-up with correct prop continuity | none | none |
| Silence/breath/pause | hold reaction or finish action; no random blinking loop | none | none |
| SFX moment | show exact contact/motion that produces the sound | none | none |

**Narration priority in the mix:** voice must remain clear. Background ambience and music should never compete with consonants or emotional pauses. Keep SFX very low and remove any effect that does not have a visible cause.

---

# 10. Anti-error checklist — required before every render

## 10.1 Audio and narrative order

- [ ] Every shot corresponds to the narration actually heard during its frame range.
- [ ] No prior/next scene is shown prematurely unless intentional foreshadowing is explicitly designed.
- [ ] Exact anchor phrase was located in the supplied audio; no guessed timestamp.
- [ ] Every character quote maps to the correct speaker or remains clearly narrator-VO.
- [ ] No lip-sync on narration-only passage.
- [ ] Pauses and breaths are not cut off by unnecessary scene changes.
- [ ] Final shot remains through the last emotional sentence and audio tail.

## 10.2 Character identity and acting

- [ ] All character proportions, hair, clothing and facial identity match approved model sheets.
- [ ] Mitu’s emotional progression is visible without random exaggerated movement.
- [ ] Amena’s loneliness and later joy are distinct but understated.
- [ ] Karim is respectful and humble; never staged as replacing Anwar.
- [ ] Piu behaves like a child, not like an adult moral lecturer.
- [ ] Listening characters react naturally; no group-wide synchronized blinking/nodding.
- [ ] No one stares at the camera unless the shot explicitly calls for it.

## 10.3 Physical action and object contact

- [ ] Every reach has anticipation and a clear target.
- [ ] Hand shape/position aligns with the cup handle, phone, bag, sari cloth, photo frame and doll.
- [ ] No extra hand, detached wrist, phantom finger, floating object or intersecting limb.
- [ ] Each prop changes position only through visible contact or a motivated cut.
- [ ] Feet are planted; no moonwalking or foot sliding.
- [ ] Character height matches chair/table/door/shop counter scale.
- [ ] Cloth follows grip and gravity; sari pattern does not swim.
- [ ] Chair sitting/standing has believable weight transfer.

## 10.4 Environment and camera

- [ ] Bangladeshi architecture, household objects, clothing and market details are contextually plausible.
- [ ] Same house geography is maintained across all returns to Amena’s home.
- [ ] Three-plane depth is coherent; parallax layers do not float independently.
- [ ] Texture belongs to its material and does not become uniform noise.
- [ ] Lighting direction remains consistent within the shot.
- [ ] Camera movement is motivated and smooth; no random zoom/shake.
- [ ] Shot variety follows story beats; avoid repetitive front-facing tableau.
- [ ] Background motion stays secondary and never steals the focal point.

## 10.5 Hero props and emotional symbols

- [ ] P01 crack location, handle direction and ceramic appearance never change.
- [ ] P02 glasses remain the same object; loose temple consistent.
- [ ] P03 photo remains Anwar’s same portrait and returns to same wall position.
- [ ] P04 blue sari is the same garment in wedding image and final pleat scene.
- [ ] P05 new cup is visibly different from P01 and is the one Mitu drinks from at the end.
- [ ] P06 sewing machine remains in Shiuli’s family home and is not discarded.
- [ ] P07 doll appears only after Karim gives it to Piu.
- [ ] P08 garland appears for the anniversary, not earlier.
- [ ] P01 is never used as the new household drinking cup.
- [ ] Empty chair remains ordinary and physically integrated into the final room.

## 10.6 Render QC

- [ ] Final output is 1920×1080, 16:9, 24 FPS.
- [ ] No missing frame, black flash, sudden spawn/despawn, flicker or accidental crop.
- [ ] Bengali text and conjuncts render correctly.
- [ ] Bubble never covers face, head, hands or hero prop.
- [ ] Music and SFX stay under narration.
- [ ] Whole video is reviewed from start to finish, not only selected screenshots.
- [ ] Critical contact frames are inspected: cup wash/place, pocket chocolate, farewell hand-on-head, hospital glasses, near-falling cup, hand-holding Shiuli, Piu hug, photo hanging, sari correction, cup hand-off.

---

# 11. Recommended production review gates

Full video render-এর আগে এই project-কে তিনটি approval gate-এ ভাগ করো:

### Gate A — Character and prop approval

- Mitu, Amena, Anwar, Rakib, Mahbub, Piu, Karim and Shiuli-এর turnaround + expression sheet.
- P01–P12 hero prop sheet.
- P03 photo wall module and Amena house layout.
- Blue sari material/fold test; cup crack and handle-side test.

### Gate B — Five-shot acting test

এই exact story থেকে পাঁচটি short test shot বানাও:
1. S02 cracked cup insert and Mitu’s thumb movement.
2. S14 Anwar’s hand on Mitu’s head at rickshaw farewell.
3. S32 Amena’s “money cannot talk” explanation, with Mitu listening.
4. S45 Shiuli’s sewing-machine memory matched to Mitu’s cup memory.
5. S78 Mitu correcting Amena’s sari pallu, with believable two-hand cloth contact.

**Pass condition:** silhouette, expression, hand contact, fabric behavior, timing and perspective all work at 1920×1080/24FPS. No generic one-pose animation.

### Gate C — Audio-synced animatic

- Full narration audio aligned with all shot anchors.
- Temporary flat-colour blocking and camera timing.
- Confirm no narration/visual scene order mismatch.
- Confirm whether dialogue voices are separate or single narrator.
- Approve pace and emotional holds before detailed texture/lighting render.

Only after Gate C should the agent finish the full visual pass. This prevents spending hours polishing scenes that later need to move because the audio timing was wrong.

---

# 12. Final direction to the AI animation agent

Read the complete source script and this storyboard together with `Bengal_Lived_in_Motion_Storybook_Style_Bible.md`. Treat the Style Bible as the visual authority and the narration audio as the timing authority. Build an original, expressive, code-based 2D animated film in Remotion at 1920×1080, 24 FPS.

Do not copy the distinctive assets, character designs, title cards, exact palettes, speech bubbles, compositions, shot sequences or animation paths of any reference creator. Use the broad accessible simplicity only as a design lesson; create a unique visual identity for this production. Character silhouettes stay clean and readable, while acting must be rich: eye direction, brows, body posture, weight shift, hand gesture, anticipation, follow-through, listening response and natural object interaction. Backgrounds must feel lived-in and recognizably Bangladeshi through researched architecture, household objects, local shops, materials and environmental details. Texture must be selective and material-specific.

Implement every prop and location consistently. Keep the cracked cup, glasses, Anwar’s photo, blue sari, new blue cup, sewing machine, doll and memorial garland exactly consistent with the continuity ledger. Do not allow hand/object intersections, extra limbs, foot sliding, floating walk cycles, incorrect perspective, sudden spawning, inconsistent occlusion, face-covering speech bubbles or characters staring at camera without reason.

Most importantly, do not assign shot duration by intuition. Analyze the actual supplied narration audio, find every anchor phrase, map the start/end times to 24 FPS frames, and let the audio determine the edit. The visual must follow what the narrator is saying at that exact moment. If the script and the audio differ, the audio wins for timing and the original script remains the story reference. Render an audio-synced animatic first, review it, then complete detailed animation. Review the final export in full before delivery.

**The emotional centre is not “a new husband replaces the old father.” The story’s visual truth is: Anwar’s memory remains in the photograph and the old cup; Amena continues living; Karim respectfully takes the second chair. The final composition must express all three facts at once.**

---

**End of storyboard — Bengal Lived-in Motion Storybook edition.**
