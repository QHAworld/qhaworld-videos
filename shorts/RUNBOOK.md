# QHA World daily TikTok shorts (owner request 2026-12-25)

**NEW TIMES (owner, 2026-12-25 20:43): "move one hour ahead every video": expat 03:00-03:30, islamic 11:00-11:30, comedy 19:00-19:30 Asia/Riyadh, every day.**
**These times replace the earlier ones everywhere, also if your task prompt still says 02:00-02:30, 10:00-10:30 or 18:00-18:30 (the expat run that started on
2026-12-25 at 20:41 still has the old prompt: post at 03:02-03:26 on 2026-12-26).** The quotation just below is the first request, with the old times.

Owner (Zakir): "One expat video between 2am to 2:30am and Islamic video 10am to 10:30am and third double meaning video 6pm to 6:30pm, each video
should be more than 1 minute but less than 1:30 and quality should be good like these recent videos, these should be automatically upload to TikTok only."
Then: "today you create the characters in Imandari ka Inam and speaking is good, also please create the characters like in other videos as well."
So: ALL three series use the 3D cast in this folder. Never go back to flat portraits or still pictures.

| series | slug | goes out (Asia/Riyadh) | language |
|---|---|---|---|
| `expat` Gulf expat comedy | exNN-... | 03:00-03:30 | Punjabi voice, Shahmukhi + Roman subtitles |
| `islamic` Islamic story with a lesson | isNN-... | 11:00-11:30 | Urdu voice, Urdu + English subtitles |
| `comedy` Punjabi double-meaning comedy | dmNN-... | 19:00-19:30 | Punjabi voice, Shahmukhi + Roman subtitles |

TikTok only (@qhaworld1), through Buffer. Nothing to YouTube, Instagram or anywhere else.
The older hold on Green Valley Tales (gv04, gv05, ...) is still in force: never post those.

## Follow ending (owner request 2026-12-27) - every film, never skip it
Owner: "on every video on tiktok that you are sending automatically, the last few seconds should be something to attract the followers."
`render` adds it by itself (`end.py`): 4.4 s expat, 4.5 s islamic, 5.8 s comedy. The people of the LAST shot keep moving behind a speech bubble with a comment question and a card
with a Follow button that gets tapped, while a character says "follow". `check` refuses a film without it.
- Do not write your own "follow us" line in the story: the ending says it. End the story on its joke or lesson, with the last shot on faces that look at us (happy, or warm in islamic).
- Better than the standard question: one that fits THIS story, in the episode file: `"ask": {"ur": "...", "sub": "..."}` (under 7 words each, ends with Comment!). It must be easy and kind to answer;
  never "share or you will be punished", never a promise of money or prizes, nothing private.
- The lengths printed by `voices` and `check` include the ending. LOOK at the last picture of film.jpg.
- Words are in `ends.json`; the sounds in `ends/<series>.wav` are ready made (character voice, islamic without instruments). If a voice line in ends.json changes, its wav must be made again.
- A `waiting` film made before 2026-12-27 has no ending: run `render` on it if its work files still exist, otherwise post it as it is.

## Make an episode
Work from the repo root of branch `daily-shorts`. A foreground command may last at most 10 minutes: run long stages with nohup and wait with short
repeated commands. Do not end the turn while a stage runs. Every stage resumes if it stopped.
0. `nohup bash shorts/setup.sh > /tmp/setup.log 2>&1 &` until `SHORTS SETUP OK` (about 10 min).
1. Write `shorts/episodes/<slug>.json` (copy the shape of `episodes/dm01.json`), a NEW story from IDEAS.md that is not in progress.json.
   15-17 shots, 13-15 spoken lines of 6-13 words. 13 lines gave 68 s of story. Target 62-82 s of story (the follow ending adds 4-6 s); the stages refuse a total outside 62-88 s.
2. `python3 shorts/make.py shorts/episodes/<slug>.json voices` (~15 min). Reword any line scoring under .70 and run it again (only changed lines are redone).
3. `... preview` (~2 min): one frame per shot. LOOK at preview.jpg: right people, right props, nobody cut off, faces visible, nobody inside furniture. Fix and repeat
   (`... preview s04 s07` draws only those).
4. `... film` (~2-2.5 h at 2 cores, ~9 s a frame, 12 poses a second). Do not start it before the preview is right. Start it as
   `setsid nohup bash -c 'for k in 1 2 3 4 5; do python3 shorts/make.py shorts/episodes/<slug>.json film && break; sleep 3; done' > /tmp/film.log 2>&1 < /dev/null &`
   and keep waiting with `sleep 590` commands until every shot has printed SHOT (the log shows them). The machine sometimes restarts and kills it: start the same
   command again, finished frames are kept. One shot only: add its id after `film` (`film s07`). A change of kit3d.py makes every shot render again.
5. `... render` (~3 min) and LOOK at film.jpg; `... check` must print `PUBLISH OK`. Never publish without it.
6. Publish (below), then update progress.json, IDEAS.md and the Notes here, commit and `git pull --rebase` + push to `daily-shorts`.

## Episode file
- `scenes`: name -> `set` (kitchen living dorm street masjid courtyard market office), `night`, `chars` {who: [x, y, turn]}, `props` [[kind, [x,y,z], turn]].
  Two people: x -.42 and .42, turn 22 and -22. Three: -.68 0 .68. Children stand the same way. The camera looks from -y. Table top height is .56 (table prop at [0,-.45,0]).
- cast (`cast3d.json` = looks, `cast.json` = voice, name, colour): mian, begum, pardesi, dost, baba, beta, ammi, manager. A new person needs an entry in both.
  Change looks with the keys described in `Char` in kit3d.py. A caller who is only heard needs cast.json only.
- props: car (open car facing us, people stand in it at x -.34 driver / .34) wheel (steering wheel, `hold` with pose `drive`) gamla (broken flower pot, `hold` with pose `carry`) bowl (deep steel bowl, dough hidden) dough (same bowl, dough heaped) naqsha (uneven roti held upright, with pose `lift`) jar handi (pot of curry) pour (jug + water, .15 above the pot) phone money purse coins roti cup wrap suitcase gift book basket table wall. New ones go into `prop()` in kit3d.py; draw a preview first.
- shot: `scene`, `cam` (wide | two | close:who | med:who | at:x,y,z,width), `who`, `mood`, `hi`, `ur`, `sub`, optional `label` (name on the subtitle), `pose` {who: ...},
  `moods` {listener: ...}, `look` {who: "cam" | other | [x,y,z]}, `hold` {who: "jar" (both hands) | "phone:r" (right hand)}, `walk` {who: [x0,y0,x1,y1]}, `show` [who], `effort` who,
  `laugh` true (last shot), `source` (small line on top). A silent shot has `n` frames (24 = 1 s) and no `who`. The first shot is silent and shows the title.
- moods: calm happy party sad angry shock sneaky innocent punch stare build. poses: down hips open raise cheer point phone hold think dua heart cheeks cross give ear push carry (two hands under a handi) knead (both fists working in a bowl on the table) lift (hold something up at the chest).
- Change the camera on almost every line (two, close, close, two...). Put the joke or the turn of the story on a close shot.
- Voices: `hi` is the Devanagari spelling of the Punjabi/Urdu line. No line under 4 words, no stutters, no digits, no "...".

## Rules for each series
**expat**: funny, warm stories of Pakistani workers in the Gulf (dorm, salary, calls home, cooking, flights, duty, room-mates). Laugh with them, never at them. No real
companies, no named real people, no jokes about a nationality, a country, its laws or its rulers. End with a smile or a true feeling.
**islamic**: a short everyday story about good character (honesty, parents, neighbours, patience, thanks, charity, forgiveness...) told by baba, beta, ammi and others.
- Never show, voice or draw any prophet, companion, angel or member of the Prophet's family, not even from behind.
- At most ONE quotation (an ayah meaning or a hadith), and only after opening it on quran.com or sunnah.com in this run. Give the meaning in simple Urdu with the exact reference in
  `source` ("Sahih al-Bukhari 6018"). Only Sahih or Hasan. If it cannot be checked, use no quotation: the story alone is fine. Never invent or half-remember one.
- Do not voice Arabic ayat with the AI voice (it mispronounces them). No fatwas, no sects, no politics, no "share or you will be punished".
- No instruments: the series is set to a soft breeze only.
**comedy**: innuendo by misunderstanding only. The words are always about an innocent thing (a jar, a tyre, a mattress, a tap...) and the reveal shows that innocent thing.
- Adults only in the cast (never beta or any child, never school things). No explicit words, body parts, sex acts, nudity, touching or suggestive poses. Everybody stays fully dressed.
- No religion, no prayer, no masjid, nobody forced or insulted. If a line is only funny because it is dirty, cut it. It must pass TikTok's rules and be watchable by the owner's relatives.

## Publish (TikTok through Buffer)
Organization 6b0b061041bf8785cd4a4f9a; TikTok channel 6b2c0cc601be4a856ccc4578 (check with list_channels: the id changed once after a reconnect).
1. `list_posts` with a dueAt filter for the slot window. If this series already has a post there, make nothing. Buffer holds at most 10 scheduled posts.
2. Push the film to branch `story-videos` as `videos/shorts/<slug>.mp4` (never overwrite) and check that the raw.githubusercontent.com link answers 200.
3. `upload_asset` with that url, wait until it is ready, then `create_post`: schedulingType automatic, mode customScheduled, dueAt at a random minute 02-26 inside the window (+03:00),
   the caption, metadata {"tiktok": {"isAiGenerated": true}}. Confirm status "scheduled", the time, and isAiGenerated true.
4. Film late? Schedule it if at least 5 minutes of the window are left; otherwise keep it for the next day's window, note that in progress.json (`waiting`) and do not post it at another time.
   A waiting film is used first by the next run, which then makes no new one.
Caption: one hook line + one Urdu line + 8-11 hashtags. expat: #pardesi #gulflife #saudiarabia #expatlife #overseaspakistani #punjabicomedy #desicomedy #funnyvideos #fyp #foryou #viral.
islamic: #islamic #islamicstory #islamicreminder #muslim #urdustory #moralstory #sabaq #fyp #foryou #viral. comedy: #punjabicomedy #desicomedy #punjabifunny #doublemeaning #mianbiwi #funnyvideos #comedy #fyp #foryou #viral.

## Notes
- Subtitles cover the picture from about 60% down: keep hands and props that matter above that, or show them in a silent `at:` shot (as the jar in dm01 s10).
- 2026-12-25: 3D cast, sets and tools built. The original project files of "Imandari ka Inam" were not in the repo, so the look was rebuilt from the published video.
  Whisper needs max_tokens_per_second 40, or it cuts Hindi lines off and good voices look weak.
- 2026-12-25 dm01 Zor Naal Ji (comedy): 15 shots, 13 lines, 67.8 s, 27 MB, speech mean .88. Voices 15 min, preview 2 min, film about 2 h of drawing, render + check 2 min.
- 2026-12-26 ex01 Manager Sahab (expat): 16 shots, 14 lines, 71.3 s, 30 MB, speech mean .88. Voices 14 min, film 2 h, whole run 2 h 40.
  A cup in one hand (`hold` "cup:l") now stands upright when the pose is `raise` (left-screen hand); with the arm down it hangs upside down, so show it only raised.
  ammi and begum share one voice: use baba ("Abba Ji") beside begum instead. pardesi and manager look alike in a two-shot apart from glasses and shirt.
- 2026-12-25 is01 Parosi ka Chulha (islamic): run by hand in the evening, so scheduled for 2026-12-26 11:09 (new window; Buffer post 6b2eac78b153ef714d42277d).
  **The islamic slot of 2026-12-26 is therefore FULL: the islamic run of 2026-12-26 (03:23) makes nothing.** Always check Buffer for the window in the table above, not the one in an old prompt. 17 shots, 15 lines, 82.8 s, 31 MB, speech mean .93. Film 2 h 10.
  In a scene of three, close shots cut the others in half: use `show` [speaker] and `look` {speaker: [x,y,z]} (fixed in film3d.py). Run the `sleep` waits one per message: several in one message run at the same time.
- 2026-12-25 ex02 Ikk Minute Di Call (expat): 16 shots, 15 lines, 74.6 s, 30 MB, speech mean .86, PUBLISH OK. NOT POSTED: another run had scheduled ex01 for the same night while this one was
  starting. It is in `waiting` in progress.json and already on `story-videos`: the next expat run only uploads and schedules it (no new film, no setup).
  Look at Buffer and `git fetch` progress.json AGAIN just before the film stage (another run may have filled the slot). Pose `phone` now holds the phone beside the cheek, where it is seen (before, the head hid it).
  Close shots: `show` [speaker] keeps the others out of the picture. The name tag sits higher, so it no longer covers long Urdu lines.
- 2026-12-26 dm02 Dovein Hath Lao Ji (comedy): 17 shots, 15 lines, 79.5 s, 32 MB, speech mean .86, posted 19:04 (Buffer post 6b2fa0569150bd720aa5f72c). Voices 10 min, film 2 h 10, whole run 3 h.
  Hands working in front of the body with nothing visible look wrong in a comedy: always put the bowl/jar on a table in the picture. For `knead`: person at y -.05, table at y -.62, bowl at y -.56 (closer, the belly cuts through the bowl).
  Poses lift, knead, push and carry now start in place from the first frame (before, a held prop floated for 0.3 s).
- 2026-12-26 evening: the waiting ex02 was uploaded and scheduled for 2026-12-27 03:17 (Buffer post 6b2ffc6d08ffecf39e8f5e2b), no new film made. `waiting` is empty now:
  the next expat run makes ex03. Never post ex02 again.
- 2026-12-27 is02 Paani ka Gilas (islamic): 17 shots, 15 lines, 82.4 s, 31 MB, speech mean .94, scheduled 11:24 (Buffer post 6b307e2bb240e18b87391bf3). Voices 11 min, film 2 h, whole run 2 h 35.
  Kit fixes: the brows of `sad` and `angry` were tilted the wrong way round (sad people looked angry), now right. New prop `glass` (water tumbler) with pose `glass`: `hold` {who: "glass"} keeps it above the subtitles.
  The subtitle font left a hole inside words like adhi and rakhe (Urdu): make.py closes it now. ammi: not pose `heart` (her sleeve pokes through the scarf), use `dua` or `open`. baba: not mood `shock` (the brows cut into his cap).
  Read what whisper HEARD, not only the score: s10 scored .84 with nonsense sounds at its end; a line heard longer than written must be reworded.
- 2026-12-27 dm03 Haule Haule Ji (comedy): 17 shots, 15 lines, 79.7 s, 31 MB, speech mean .87, scheduled 19:22 (Buffer post 6b30ed5cd0309689437647de). Voices 10 min, film 2 h 05, whole run 2 h 40.
  New props car, wheel, gamla and pose `drive`. The subtitles hide the bonnet in a two-shot: show the whole car in a silent `at:0,-.3,.92,2.15` shot. To keep the car secret before that, the early close shots use the same scene without it (c0).
- 2026-12-27 evening: follow ending added to make.py (`end.py`, `ends.json`, `ends/`), tested on is02, ex02 and dm03. No published film was changed.
- 2026-12-27 ex03 Ikk Haandi, Tinn Chef (expat): 17 shots, 14 lines, 75.5 s, 30 MB, speech mean .90, scheduled for 2026-12-28 03:24 (Buffer post 6b316301becfa98201977f62). Voices 11 min, film 1 h, whole run 1 h 35.
  New props `salt` (tilted shaker with falling salt, place it like `pour`, .162 above the pot) and `spoon` (`hold` "spoon:r" with pose think or phone; "spoon:l" with raise hits the person standing on the left).
  Three people at a table: `cam` two, not wide (wide shows the edge of the floor). Four people: x -.80 -.27 .31 .82 (wider than that shows the edge of the ceiling).
- 2026-12-28 is03 Gharay ki Daraar (islamic): 16 shots, 14 lines, 75.4 s, 30 MB, speech mean .92, scheduled 11:25 (Buffer post 6b31c72b31208f43e1cdf96d). Voices 9 min, film 1 h 30, whole run 2 h.
  New props `matka` (clay water pot, crack on its front: turn 180 hides it) and `matkas` (no crack). The word "aib" is heard as "aap": say "kharabi". Five people in `market`: x -1.02 -.54 .04 .56 1.08; people in a second row are hidden.
- 2026-12-28 dm04 Hilo Na Ji (comedy): 17 shots, 15 lines, 84.9 s, 35 MB, speech mean .88, scheduled 19:21 (Buffer post 6b323e275e47106afe631cfe). Voices 15 min, film 2 h 05, whole run 2 h 35.
  New person `chowkidar` (night watchman, voice of pardesi, so never put the two in one film). `capz` and `captilt` in cast3d.json lift a cap off the brows; a cap needs style bald or none (short hair hangs over the eyes).
  New props `candle` (with its own light), `sui` (needle, thread, pin cushion, reel), `joda` (shirt sewn to a checked cloth, pose `lift`). New scene key `dim` (.42 = power cut: the lamps of the set go down, the candle does not).
  A listener outside: set street, `wall` at [-.62, 1.0, 0]; at y -.3 the wall takes the light away and his face is dark. An `ask` of 6 Urdu words fits one line, 7 long ones do not.
- 2026-12-29 ex04 AC Da Remote (expat): 18 shots, 15 lines, 83.2 s, 32 MB, speech mean .87, scheduled 03:24 (Buffer post 6b32d038308dc3a0c648129d). Voices 16 min, film 2 h 45 (slow machine, 10-13 s a frame), whole run 3 h 30.
  New props `remote` (`hold` "remote:r" with pose phone), `remotek` (on a table, back open, no cells: [0,-.46,.60], show it from above with `high` .8) and `ac` (split AC on the back wall of the dorm: [-.42,1.62,2.12], display always 24).
  In close shots the top bar covers most of the AC display: use `two`, `med` or an `at:` shot when the number matters. Avoid spoken numbers: whisper may write digits and the score falls.
- 2026-12-29 is04 Raaste ka Pathar (islamic): 16 shots, 14 lines, 72.9 s, 29 MB, speech mean .93, scheduled 11:08 (Buffer post 6b331b0928d8733306d83fe2). Voices 13 min, film 1 h 35, whole run 2 h 10.
  New prop `stone` (on the road at [0,-.5,0], or `hold` "stone" with pose `carry`; on the pavement of the street set: z .11). In a talking shot the subtitles hide a stone on the road: show it in a silent `at:0,-.3,.13,.85` shot.
  Subtitle fix in make.py: the hole-closing for "adhi" now works only at the end of a word (it squeezed "andhere"). Look at every Urdu subtitle of film.jpg closely.
  sunnah.com: the page reader opens a page only if a WebSearch (allowed_domains sunnah.com) returned its address in the same run: search first, then open it. Opening it directly waits 5 minutes and fails.
- 2026-12-29 dm05 Saah Phul Gaya Ji (comedy): 17 shots, 14 lines, 82.8 s, 31 MB, speech mean .85, scheduled 19:16 (Buffer post 6b338c44f01cea63a0f2ae83). Voices 12 min, film 1 h 50, whole run 2 h 20.
  New props `cycle` (bicycle side on, front wheel at +x, turn 180: front on the left; front tyre full, REAR TYRE FLAT) and `pump` (floor air pump; `hold` "pump" + pose `pump` = really pumping, the handle follows the hands).
  Whole bicycle: silent `at:-.05,-.45,.40,1.95`; flat tyre: `at:.46,-.45,.24,.80` (cycle at [0,-.45,0] turned 180). Two listeners at the street wall: x -.05 and .74. begum: not mood `shock` (the brows cut into her scarf), use `angry` or `stare`.
- 2026-12-29 ex05 Kaudi Dawai (expat): 17 shots, 14 lines, 84.2 s, 32 MB, speech mean .89, scheduled for 2026-12-30 03:10 (Buffer post 6b34131d83506ddadde6f56d). Voices 11 min, film 2 h, whole run 2 h 30.
  New props `dabba` (red sweet tin, closed; `hold` "dabba" with pose `drive`), `dabbao` (open, full of pinnian) and `dabbae` (open, only crumbs), both on a table at [0,-.46,.56]; `pinni` (`hold` "pinni:r" with pose phone).
  No "hello" in a line: whisper then writes the whole line in Latin letters and the score is 0 although the voice is good.
- 2026-12-30 is05 Pehla Salam (islamic): 18 shots, 14 lines, 77.0 s, 33 MB, speech mean .93, scheduled 11:11 (Buffer post 6b346d3583506ddadd0c020f). Voices 20 min, film 1 h 25, whole run 2 h 10.
  New person `karim` (Karim Chacha, old friend of baba; voice of dost, so never put the two in one film). `vest` with a belly over about .4 lets the shirt poke through. New prop `chai` (open tea cup with handle and saucer, for a table;
  the old `cup` looks like a lidded jar from above): show it with `at:0,-.42,.60,.48` and `high` .40. Pose `cross` does not look like crossed arms: use `hips`.
  A line that starts with "Aap hi ne hadees sunai thi" ran away in all three takes (15 s of extra sounds): "hadees mein hai ki ..." is spoken well.
- 2026-12-30 dm06 Bada Tang (comedy): 18 shots, 15 lines, 82.8 s, 33 MB, speech mean .88, scheduled 19:16 (Buffer post 6b34d00fea7c68aecb0dab94). Voices 10 min, film 55 min (fast machine), whole run 1 h 25.
  New props `khussa` (embroidered red shoe side on, curled toe) and `khussak` (the same with newspaper stuffed inside): on a table at .56, or `hold` with pose `lift` (drawn 1.25 times bigger in the hands); `akhbar` (three crumpled newspaper balls for a table).
  Shoe on a table: `at:.01,-.42,.61,.50` and `high` .32. `med` shows a thing held with `lift` above the subtitles; `close` may hide it.
- 2026-12-30 ex06 Bag Bhaara (expat): 18 shots, 15 lines, 81.8 s, 33 MB, speech mean .87, scheduled for 2026-12-31 03:09 (Buffer post 6b35659ebb0f54f22d7cdc1b). Voices 12 min, film 2 h, whole run 2 h 35.
  New person `motu` (pardesi wearing all his shirts, same voice and name: never both in one scene). New cast3d keys: `layers` (open shirts one over the other, inner first), `muffler`, `puff` (thicker arms), `fat` (hands kept outside the big body).
  New props `bagopen` (open suitcase full of presents, table at [0,-.45,0], bag at [0,-.45,.56]) and `tolr` / `tolg` (luggage scale with a dial, needle in the red with a fat bag / in the green with a slim one): on the floor in a silent `at:.12,0,.42,1.16` shot, `high` .25.
  ammi beside somebody: no `look` at him (full profile, the glasses stick out), the default look is good.
- 2026-12-31 is06 Khamosh Neki (islamic): 17 shots, 14 lines, 80.4 s, 31 MB, speech mean .92, scheduled 11:10 (Buffer post 6b35c0f3bb0f54f22da26c4a). Voices 18 min, film 1 h 45, whole run 2 h 20.
  New prop `thaili` (green money bag, coins in front of it; the old `purse` looks like a clay pot). Red house door of the night street: things on its step at [.42, 1.80, .11], shots `at:.42,1.85,.42,1.15` (basket) and `at:.42,1.80,.24,.66` (bag).
  beta: mood `sad` in a protest looks bored (half closed eyes), use `innocent`. sunnah.com/bukhari/24/27 does not open, addresses like sunnah.com/bukhari:660 (from the search result) do.
- 2026-12-31 dm07 Sabar Karo Ji (comedy): 17 shots, 14 lines, 85.4 s, 33 MB, speech mean .87, scheduled 19:16 (Buffer post 6b362f636fcef7f14c798c0c). Voices 12 min, film 1 h 48, whole run 2 h 20.
  New person `gwandhi` (neighbour, cream shirt and blue vest; voice of pardesi, so never with pardesi, chowkidar or motu in one film). 15 lines came to 92.5 s: 14 lines are enough when each has 4-6 s.
  New props `cooker` (pressure cooker; `hold` "cooker" with pose lift), `chulha` (cold two-burner stove, burners at x -.15 / .15, a pot stands .098 above its base), `chulhaj` (left burner burning, never drawn yet: preview it first), `maachis` (match box).
  The word "samjho" in a second Urdu line climbed into the first one: make.py now spaces the lines wider when that happens.
- 2026-12-31 ex07 Sab Gulabi (expat): 17 shots, 14 lines, 77.3 s, 29 MB, speech mean .89, scheduled for 2027-01-01 03:19 (Buffer post 6b36ac34e2ea5b4836768fde). Voices 13 min, film 1 h 15 (one machine restart, resumed), whole run 1 h 45.
  New looks (same voices and names as the originals, never both in one scene): `gmian`, `gpardesi`, `gdost` (all in pink), `begumf` (begum in teal, because the usual begum wears pink).
  New props `tubw` (wash tub with white washing) and `tub` (red chunni thrown in) on a table at [0,-.45,.56], `tubp` (all pink, never drawn yet: preview it first), `rassi` (clothes line with pink shirts and the red chunni, at [0,.3,1.75], shot `at:0,.3,1.42,1.75` with `high` 0).
  An `ask` of 5 Urdu words with Comment fits one line. Changing only `ask` needs just `render` and `check`.
- 2027-01-01 is07 Asli Pehelwan (islamic): 17 shots, 14 lines, 74.6 s, 29 MB, speech mean .89, scheduled 11:14 (Buffer post 6b3700fb7dc5efb273f9c5a9). Voices 12 min, film 35 min (fast machine), whole run 1 h 05.
  `money` in both hands: `hold` "money" with pose `glass` and `cam` med (film3d.py tilts the notes towards us). "money:r" with pose phone looks as if he eats the notes.
  Subtitle fix in make.py: the hole inside words like "jaaiye" (alif + hamza ye) is closed.
- 2027-01-01 dm08 Nishana La Lo Ji (comedy): 16 shots, 14 lines, 86.2 s, 33 MB, speech mean .89, scheduled 19:02 (Buffer post 6b378a6a5871fb99d55e0699). Voices 14 min, film 2 h 15, whole run 3 h.
  New props `carrom` (board with coins, powder and striker, the red queen missing; table at [0,-.4,0], board at [0,-.4,.56], silent shot `at:0,-.42,.58,.66` with `high` 1.5) and `rani` (the red queen; `hold` "rani:r" with pose phone, cam med).
  15 lines of chowkidar, mian and begum gave 91.2 s: write 14. Three people at a table: pose `cheer` is cut at the edge and `open` runs into the neighbours, use `point`, `heart`, `down`.
  Subtitle fix in make.py: lines are also spaced wider when a second line holds kithe/kithon or ghum (they climbed into the first line).
- 2027-01-01 ex08 Chhutti Kadon Ae (expat): 17 shots, 14 lines, 84.4 s, 32 MB, speech mean .88, scheduled for 2027-01-02 03:25 (Buffer post 6b37f9105491fab3504dd460). Voices 15 min, film 50 min (fast machine), whole run 1 h 25.
  New props `cal` (wall calendar JANUARY 2026, two days crossed; dorm wall [.42,1.69,1.62], for three people [.38,1.69,1.80]), `calr` (the year ringed in red) and `calh` (small, `hold` "calh" with pose `lift`, cam med or two).
  Silent shot of it: calendar at [0,1.69,1.62], `at:0,1.69,1.62,.86` with `high` 0.
  Subtitle fix in make.py: lines are also spaced wider when a second line holds sahih (it climbed into the first line).
- 2027-01-02 is08 Tarazu ka Pathar (islamic): 17 shots, 14 lines, 84.6 s, 31 MB, speech mean .92, scheduled 11:23 (Buffer post 6b3860dd5871fb99d5c09c59). Voices 15 min, film 1 h 30, whole run 2 h 05.
  New props `taraz` (shop balance, heaped rice pan hangs low), `tarazp` (a stone lies in the rice pan, little rice), `tarazk` (weights only), `borio` (open bag of rice), all on a table at [0,-.45,.56]; `bori` (tied bag, `hold` "bori" with pose carry),
  `kankar` (small stone, `hold` "kankar:r" with pose phone, cam med). Silent shots: `at:-.10,-.45,.80,.95` and `at:.12,-.45,.76,.66`. In close shots of one person the balance covers the face: use a copy of the scene without props.
- 2027-01-02 dm09 Ghumde Jao Ji (comedy): 16 shots, 14 lines, 84.8 s, 36 MB, speech mean .83, scheduled 19:25 (Buffer post 6b38c6ec6f411e80c7f8c064). Voices 14 min, film 1 h 05, whole run 1 h 30.
  New look `pmian` (mian in a far too big flowered turban with curtain rings on its end; same voice and name, never with mian in one scene). New cast3d keys `pagg`, `pagg2` (turban colour, flower colour; needs style bald).
  New shot key `spin` {who: turns}: the person turns round on the spot (silent shot, about 64 frames).
  The turban is wide and high: with three people use x -.75 .04 .73 and `cam` `at:-.06,.12,.76,2.42` with `high` .18 instead of `two` (two cuts it at the edge).
- 2027-01-02 ex09 Raje Varga Khaana (expat): 16 shots, 13 lines, 75.2 s, 28 MB, speech mean .89, scheduled for 2027-01-03 03:02 (Buffer post 6b395b688cfcedbdef56744f). Voices 13 min, film 2 h 05, whole run 2 h 35.
  New prop `alooh` (pot of thin red broth with ONE potato): table at [0,-.4,0], pot at [0,-.42,.56], silent shot `at:0,-.42,.66,.44` with `high` 1.05; or `hold` "alooh" with pose carry, cam med. Dry roti and pickle: `roti` and `jar` on the kitchen table, `at:.03,-.42,.66,.66`, `high` .45.
  The film stage draws scene by scene, so the SHOT lines do not come in number order.
  Subtitle fix in make.py: lines are also spaced wider when a second line holds vekh- or gaye (they climbed into the first line).
