# Green Valley Tales: daily long YouTube story (owner request 2026-12-16)
Owner (Zakir, QHA World): "on youtube everyday make the video up to 15 minutes ... the time for upload is 5 PM, before make one short and upload regarding the upload, then upload the complete video ... choose the subject should be good".
Owner answers: in ENGLISH, NOT Lion Boss, new characters, a good lesson; the teaser Short goes out at 4:00 PM.

So every day on YouTube "QHA World":
- 16:00 Asia/Riyadh (+03:00): a vertical teaser Short (20-45 s) that says the full story comes today at 5 PM.
- 17:00 Asia/Riyadh: the complete story film, 16:9, 10-14 minutes (NEVER 15 minutes or longer: unverified channels cannot upload more than 15 min).
Both are uploaded through the **Uplika** connector (YouTube account `conn_03e2eb0df1ec64db`), NOT Buffer: Buffer allows only one YouTube post a day
and the 13:00 Lion Boss Short already uses it. Make's YouTube scenario only takes 5 MB files, so it cannot carry these videos.

## The series
"Green Valley Tales": a sunny village of little wooden houses in a green meadow. Cast (keep the SAME words in every prompt, `cast` field):
- m Milo: "a small orange tabby kitten wearing a blue scarf" (curious, quick, sometimes impatient). Voice refs/m.wav
- b Bella: "a cute little white bunny rabbit with a pink bow" (wise, kind, thoughtful). refs/b.wav
- t Teddy: "a chubby brown bear cub in a green cap" (gentle, hard-working, loyal). refs/t.wav
- o Grandpa Owl: "a wise old brown owl with round glasses" (the village elder, tells short wise stories). refs/o.wav
- NO NARRATOR (owner 2026-12-17: "no single word should speak behind, all should speak only characters"). Every line is spoken by a
  character (who m/b/t/o or a new side character with its own portrait + faces.json entry); Grandpa Owl opens and closes the story and
  says the lesson + "Follow us for more stories!". The teaser lines are character lines too. refs/n.wav is not used any more.
New side characters are fine (a squirrel, a duckling, a hedgehog...), described in the prompt; no humans.
Every episode is ONE complete story with ONE clear, universal lesson (honesty, patience, sharing, kindness, gratitude, hard work, saying sorry,
listening, courage, not judging by looks, keeping promises, teamwork, not giving up, respecting elders, caring for nature...).
Family-friendly, for an international audience, no religion or politics, no brands, no real people, nothing frightening.
Story shape: calm opening in Green Valley -> a problem or temptation -> a wrong choice or a struggle -> consequences (feelings) ->
Grandpa Owl or a friend gives a short wise saying or a small story-within-the-story -> the character makes it right -> warm ending ->
Grandpa Owl says the lesson and "Follow us for more stories!" (no narrator).

## Episode file (`episodes/gvNN.json`, see gv01.json and mk_gv01.py)
- 40-48 scenes, 2-4 lines each, about 1500-1700 words in total -> 11-13 minutes. Lines short and clear (max ~30 words, plain punctuation,
  numbers as words, no "...", no stutters, no sound words in CAPS).
- `img`: ONE character per picture (two characters in one prompt get mixed: two bears, a bunny with the owl's glasses). For a moment with two
  characters show the one who acts or speaks; wide shots without characters (the valley, a kite in the sky, an object) are good between them.
  Use {m} {b} {t} {o} placeholders for the cast descriptions. Prompt + style must stay under 77 CLIP tokens (check like in the 2026-12-16 notes).
  For the bunny always add "with long ears".
- `teaser`: 4-6 short CHARACTER lines (no narrator): the hook, the problem, a question, and the last line
  "Watch <title>, the full story, today at five PM!". `teaser_scenes`: 4-5 scene ids. `thumb`: {"scene", "text": 2 short lines in CAPS
  (max ~12 letters each, a question or shock), "side": "left"|"right" (the side where the text goes, away from the character's face)}.

## Stages (one at a time in the background with nohup; a foreground command may last at most 10 min; every stage resumes)
`cd story; nohup python3 story.py episodes/gvNN.json <stage> > /tmp/<stage>.log 2>&1 &`
0. `../lion/setup.sh` first (models: RealVisXL, Chatterbox, whisper). About 15 min.
1. `voices` (~90 min): one take for every line, speech check; lines under .80 get up to 2 more takes. It prints WEAK LINES and the FILM LENGTH
   ESTIMATE. A line under .75: reword it, delete raw/ID_* and vo/ID.wav and its entry in voices.json, run voices again.
   Length must be 9.5-14.5 min; otherwise add or remove whole scenes before going on.
2. `images` (~45 min, ~55 s a picture): LOOK at sheet1.jpg / sheet2.jpg. Reject: two heads, extra legs, wrong animal, two of the same animal when
   only one was asked, a human, text, anything scary. Fix: give that scene a new "seed", delete im/<id>.png, run images again.
2b. `clips` (~5 min a scene, ~3.5-4 h for 45): every scene picture becomes a 2.7 s motion clip with LTX-Video (lion/vid.py; needs
   `LION_STYLE=1 ../lion/setup.sh` for the LTX + T5 models). Each scene needs a "move" sentence (what moves: walks, runs, hops, waves, turns
   its head, flags flutter...). LOOK at clips*.jpg; a clip that melts or grows extra legs: set "vseed" on the scene, delete cl/<id>.mp4, rerun.
2c. `talk` (~30-40 min): every line spoken by Milo, Bella, Teddy or Grandpa Owl gets a talking close-up from that character's portrait in
   `heroes/` (mouth follows the voice, blinks, head moves, a small gesture), made with talk.py (lion/talk2.py engine + `faces.json` face points).
   LOOK at talk.jpg (mouths open on the mouth, eyes blink in the right place).
3. `render` (~20 min): 1280x720 film. Each scene plays its motion clip (0.8x speed, then a slow push-in on the last frame); on every character
   line the film cuts to that character's talking shot (there are no narrator lines). Crossfades between scenes, subtitles with
   names, title card, lesson card, original gentle music (music.py).
   LOOK at film.jpg. 4. `teaser` (~2 min), LOOK at teaser.jpg. 5. `thumb`, LOOK at thumb.jpg (text readable, not on the face).
6. `check` (~5 min): every 4th line heard under the music; mean should be .85+.

## Publish (Uplika)
1. Push `<slug>.mp4`, `<slug>-teaser.mp4` and `thumb.jpg` to branch `story-videos` as videos/story/<slug>.mp4 etc. (GitHub refuses files over
   100 MB: the film is usually 60-90 MB; if it is bigger, render again with a higher -crf). Never overwrite an existing file. Check the
   raw.githubusercontent.com links return 200.
2. Uplika `media_from_url` for each (aiGenerated true; thumbnail is an image).
3. Teaser: `publish` accountIds ["conn_03e2eb0df1ec64db"], mediaIds [teaser], content = description, scheduledAt <date>T16:00:00+03:00,
   options.youtube {title: "<Title> | Full story today at 5 PM #shorts", privacyStatus "public", categoryId "24" (Entertainment),
   containsSyntheticMedia true, defaultLanguage "en", tags}.
4. Film: `publish` with mediaIds [film], scheduledAt <date>T17:00:00+03:00, options.youtube {title: "<Title> | Green Valley Tales | A Story
   About <Lesson word> for Kids & Families", privacyStatus "public", categoryId "24", containsSyntheticMedia true, defaultLanguage "en",
   thumbnailMediaId (if YouTube refuses the thumbnail because the channel is not verified, publish again without it and tell the owner), tags}.
   Description: 2-3 sentence summary, "Lesson: ...", chapters are not needed, "A new Green Valley story every day at 5 PM on QHA World.",
   "Made with AI pictures and AI voices.", 3-5 hashtags (#storytime #moralstories #kidsstories #bedtimestories #greenvalleytales).
5. `list_posts` (uplika) to confirm both are "scheduled" for the right times. Never publish now, never post a story twice.
6. Which day: Uplika `list_posts` (status scheduled, sort scheduled) shows the future story posts. The daily run makes ONE episode for the
   first day from TODAY whose 16:00 and 17:00 YouTube story posts are not yet scheduled, but only if that 16:00 is at least 1 hour after the film
   will be ready (a run takes about 8 hours with the clips and talk stages). If 2 or more future days already have their story, make nothing. Normally the job stays one day
   ahead (the run on day D makes the story for day D+1). Uplika media links expire about 48 hours after `media_from_url`, so upload and
   schedule in the same run, never more than 1.5 days ahead.
7. Commit the episode file (+ mk script), update `progress.json` (next number, done list with the date) and add a note below.

## OWNER HOLD 2026-12-22 (read first)
During the 2026-12-22 run the owner wrote: "do not upload anything on tiktok wait for my instructions" and then "and also youtube as well".
So: NO Buffer (TikTok) posts and NO Uplika (YouTube) posts until the owner gives new instructions in a session. A scheduled run may still
make the episode files, but must not publish. gv04 The Promise Seed is finished and waiting on story-videos (videos/story/gv04*.mp4,
gv04-thumb.jpg); Uplika media links expire ~48 h after media_from_url, so upload them only on the day they are posted.

## Owner feedback 2026-12-17
- "the animals should speak and walk": so every scene moves (clips stage) and every character line shows the character talking (talk stage).
- "no single word should speak behind, all should speak only characters": NO narrator lines anywhere (CHECK that no line has who "n"). Each scene opens on its moving clip for 2.4 s, then cuts to each speaker's talking shot.
  Never publish a film made only of still pictures again.

## Notes
- 2026-12-16: pipeline built. Voice refs: m = ref_f +35% pitch, b = ref_n +22%, t = ref_b +30%, o = ref_d -10% (rubberband), n = ref_n.
  Style suffix "adorable 3D animated movie still, soft warm lighting, vibrant colors, highly detailed, no text" (RealVisXL Lightning).
  gv01 The Broken Kite (honesty): 45 scenes, 122 lines, 1674 words -> 11.3 min film (59 MB), teaser 24 s. Scheduled 2026-12-17 16:00 / 17:00.
  Times: voices 75 min (+5 min retakes), images 45 pictures ~55 min + 7 redone ~10 min, render 7 min, teaser 1 min, check 5 min.
  First image pass: 7 of 45 rejected (two of the same animal in s06/s23/s37 even with one character asked: write "one single ..., alone";
  kite looked like an umbrella: say "diamond shaped paper kite"; "small paws repairing" drew a pink creature: say "no animals" for object shots).
  A line that loses its first half (score .66, heard only the end) was a long line with a comma list: split it into two short sentences.
  The voices stage first ran out of memory in the retake round (whisper + chatterbox together): fixed, R is freed before say.py runs.
  Speech check under music: mean .99. Thumbnail accepted by Uplika for the long video (check the post after publishing).
- 2026-12-17: gv01 remade after the owner's "animals should speak and walk": 45 LTX clips (~5 min each, 3.7 h; all usable on the first try),
  60 talking close-ups (~25 min), render 8 min (68 MB at 1280x720). Talking shots: a 1080x1080 square from talk2's 1080x1920 output
  (head and shoulders) in the middle of the 16:9 frame, sides a blurred copy; a 16:9 band was far too tight (faces cut off).
  Portraits: heroes/m b t o (cartoon style; the first realistic ones did not match the story pictures). The Uplika posts were updated with
  update_post (mediaIds only, options kept). The machine restarted once during clips: everything on disk survived, the stage resumed.

## DAILY SCHEDULE (owner 2026-12-17, replaces Lion Boss and Ahmed ki Kahani, which are stopped)
Each Green Valley episode goes out on ONE day:
- TikTok @qhaworld1 (through Buffer, channel 6b0b06dc8541f09ecbd59235, AI label on): the film in 3 vertical parts (`story.py ... parts`,
  cut at scene starts near 1/3 and 2/3, 3-3.5 min each) at **09:00, 13:00 and 19:00** Asia/Riyadh. Upload each part with Buffer upload_asset
  (raw GitHub url), create_post mode customScheduled, schedulingType automatic, metadata {"tiktok":{"isAiGenerated":true,"title":"<Title> 🪁 Part N"}}.
  Captions: "<Title> <emoji> Part N of 3" + one teaser line + "Part 2 today at 1 PM 👇" / "Part 3 today at 7 PM 👇" / "Full film on YouTube: QHA World 🎬".
- YouTube "QHA World" (through Uplika, conn_03e2eb0df1ec64db): teaser Short at **16:00**, full film at **17:00** (as above).
- HASHTAGS (owner 2026-12-17: "should hit the whole world, same on YouTube and TikTok"): the SAME worldwide set everywhere:
  `#storytime #animation #cartoon #kidsstories #moralstories #bedtimestories #fyp #foryou #viral #greenvalleytales` on TikTok;
  on YouTube the same without #fyp #foryou (YouTube shows the first 3 above the title: keep #storytime #animation #kidsstories first;
  the teaser Short starts with #shorts), plus YouTube tags: storytime, animation, cartoon, kids stories, moral stories, bedtime stories,
  animated story, story for kids, cartoon for kids, green valley tales, <lesson word>, english story.
- A run takes ~8 hours, so the run on day D makes the episode for day D+1 (all 5 posts for D+1 scheduled before midnight).
- 2026-12-17: gv01 The Broken Kite went out this way (TikTok parts 191.9 s / 186.3 s / 197.8 s).
- 2026-12-17 run: gv02 The Last Strawberry (sharing) for 2026-12-18: 48 scenes, 110 lines, 1430 words -> film 701 s (11.7 min, 74 MB),
  teaser 24.8 s, check mean 1.00, TikTok parts 238.0 / 223.1 / 240.2 s. 1334 words first gave only 9.4 min: write ~1450 words
  (no-narrator lines are short). Extra lines appended at the END of scenes keep the existing voice ids (EXTRA in mk_gv02.py).
  Times: setup 10 min, voices 75 min, images 48 x ~55 s + 8 redone, clips ~3.5 h (+5 redone, 25 min), talk 25 min, render 8 min.
  Pictures: the word 'red' in a bear prompt makes his cap red (say 'hungry', not 'looking at a red strawberry'); a prompt with
  'strawberry stem' still drew berries (avoid the fruit word for an empty shot); 'lying in a bed' drew two bears ('sleeping').
  Clips: a bear that bows his head turns into a cap blob, 'hops' blurs the bunny, falling leaves bury things, a bear under a big
  tree grew a second bear face in the trunk: use calm moves (blinks, sighs, ears twitch) and a new vseed.
- 2026-12-18 run: gv03 The Thank You Jar (gratitude, Bella) for 2026-12-19: 47 scenes, 107 lines, 1480 words -> estimate 10.0 min,
  film 691 s (11.5 min, 71 MB), teaser 24.1 s, check mean .98 (lowest .92), TikTok parts 233.2 / 234.5 / 223.5 s. Only m/b/t/o speak
  (a new speaking side character needs a portrait, faces.json points and a voice ref: pick ideas without one, or prepare those first).
  Times: setup 30 min (t5 download), voices 90 min, images 47 x ~55 s + decode ~40 s each on CPU (~65 min), 5 redone; clips 3.6 h + 3 redone,
  talk 17 min, render 9 min, teaser/thumb/check/parts ~15 min. Whole run ~7.5 h.
  Pictures: 'one single bunny' still drew two bunnies (s03, s15: a clay pot became a second bunny: say 'empty brown clay pot'); 'hugging a
  glass jar' put a little creature inside the jar (say 'jar full of colorful paper notes'); 'prize ribbon rosette' gave the owl a third lens.
  Clips: a night house grew a rock pile that looked like a face at the edge, a still-life drifted off the jar, the owl lost his glasses:
  new vseed + moves that say 'stays still' / 'behind its round glasses' fixed all three.
- 2026-12-22 run: gv04 The Promise Seed (patience, Milo): 46 scenes, 117 lines, 1531 words -> estimate 10.0 min, film 691.5 s (11.5 min, 76 MB),
  teaser 25.1 s, check mean .99 (lowest .83), TikTok parts 228.4 / 232.1 / 231.0 s. NOT posted (owner hold, see above).
  Voices: a one-word line ("Oh.") crashed chatterbox (out-of-range tokens in s3gen flow): never write a line under ~4 words.
  "One, two, three, four, five" scored .70 (whisper writes digits): avoid counting lines. Times: setup 25 min, voices 95 min, images 75 min,
  clips 4.2 h + 3 redone 20 min, talk 17 min, render 9 min, teaser/thumb/check/parts 15 min.
  Pictures: two bunnies (s07), two owls on a branch (s30, s45) even with 'one single ... alone': 'close-up portrait of one single ...' fixed
  them; 'sitting on a log' put a stump creature next to the bear (drop the log). Clips: kitten slid out of frame behind a tree, owl's glasses
  faded, an odd object grew in the owl's wing (holding a bag): new vseed + '..., the camera stays still' fixed all three.
  Thumbnail: the kitten in s22 was on the left, so side 'right' (check the face side on the picture before choosing).
- 2026-12-23 run: owner hold still in force (no newer instruction), Buffer and Uplika had nothing scheduled for 12-24..12-25, so gv05 was MADE
  but NOT posted. gv05 The Rainy Day Picnic (making the best of things, Teddy): 46 scenes, 127 lines, 1612 words -> estimate 10.8 min,
  film 738.3 s (12.3 min, 74 MB), teaser 24.6 s, check mean .99 (lowest .95), TikTok parts 242.0 / 246.9 / 249.4 s. Files on story-videos
  (videos/story/gv05*.mp4, gv05-thumb.jpg). Times: setup 6 min, voices 85 min, images 45 min (+5 redone), clips 2.5 h (~3.2 min each)
  + 7 redone, talk 17 min, render 18 min, teaser/thumb/check/parts 20 min. Whole run ~6.5 h.
  Voices: a teaser line came back with stray extra words in both takes (score .88 but heard "I do care" added): reword such lines.
  Pictures: two bears again in a kitchen shot (s08: 'close-up of one single' fixed it); the owl often loses his glasses in a tree hollow
  ('close-up portrait of one single {o}' brings them back); the word 'rainbow' in a bear prompt made his cap rainbow coloured.
  Clips: a bear behind a round window melted into his cap, the owl turned his back, a wing blob grew from a hollow, the kitten grew a jacket
  holding a paper boat, the bunny's ear stretched: new vseed + calm moves ending 'the camera stays still' fixed all of them.
  Two finished episodes now wait for the owner: gv04 and gv05 (upload to Uplika/Buffer only on the day they are posted).
- 2026-12-24: the TikTok @qhaworld1 channel in Buffer was reconnected: its channel id is now **6b2c0cc601be4a856ccc4578** (the old
  6b0b06dc8541f09ecbd59235 answers "Channel not found"). Use list_channels if it changes again.
  The owner asked live for a Punjabi "Mian Biwi" double-meaning comedy (not Green Valley) and said "Upload this now to the tik tok":
  videos/comedy/mianbiwi01.mp4 (story-videos) went to TikTok with shareNow, AI label on. This was for that one video only; the hold on the
  Green Valley posts (gv04, gv05) stays until the owner says otherwise.
- 2026-12-24 run: owner hold still in force (no newer Green Valley instruction), Buffer and Uplika had nothing scheduled for 12-25, so gv06
  was MADE but NOT posted. gv06 The Little Gardener (caring for nature, Bella): 47 scenes, 120 lines, 1570 words -> estimate 10.7 min,
  no weak lines, film 736.5 s (12.3 min, 72 MB), teaser 27.1 s, check mean .99 (lowest .93), TikTok parts 247.2 / 247.2 / 242.1 s.
  Files on story-videos (videos/story/gv06*.mp4, gv06-thumb.jpg). Times: setup 7 min, voices 80 min, images 70 min (+4 redone 8 min),
  clips 2.6 h (~3.3 min each) + 4 redone 15 min, talk 15 min, render 18 min, teaser/thumb/check/parts 15 min. Whole run ~6 h.
  Pictures: the owl lost his glasses on a branch and in a hollow (the hollow also grew a second face in the trunk): 'close-up portrait of
  one single {o}' fixed both again; 'picking flowers into a basket' put the bunny inside the basket ('a basket beside her' fixed it);
  'drooping wilted wildflowers in a garden' drew a healthy garden ('close-up of wilted drooping flowers with brown dry leaves').
  Bumblebee close-ups (no cast) came out fine. Clips: owl turned his back, owl's glasses slid off, bear's face vanished under the cap,
  kitten turned away: new vseed + calm moves ending 'the camera stays still' fixed all four.
  Three finished episodes now wait for the owner: gv04, gv05, gv06.
