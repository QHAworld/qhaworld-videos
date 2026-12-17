# Lion Boss: how to make and schedule one episode
Owner: Zakir (QHA World). Slots: every day **13:00 and 21:00 Asia/Riyadh (+03:00)** (owner change 2026-12-14; before that 09:00/17:00) on TikTok @qhaworld1 and YouTube "QHA World", through Buffer.
Photorealistic lion, fox and donkey in suits; Urdu voices; Urdu + English subtitles; desi music, meme sounds and TikTok edits (style 2); 62-75 seconds (owner 2026-12-10: always MORE than 1 minute); AI label always ON.
09:00 belongs to another scheduled task (Ahmed ki Kahani). Never touch, move or fill it (owner change 2026-12-14).

Episode 7 (Late Again) was made by hand on 2026-12-09 and is scheduled for 2026-12-10 09:00. Never overwrite a video file that already exists on branch `lion-boss`: use the episode number from progress.json.

## STYLE 3: ENGLISH (owner 2026-12-15, use this for EVERY new episode from now on)
The owner watched the English sample (`episodes/en17.json`, video `lion-boss-en-ep17.mp4`) and asked: "from now upload these Lion Boss videos".
So every new Lion Boss film is now: **English voices, English subtitles only, new casual-startup looks, sitcom/ukulele music, and funny face/body acting on every line.**
Everything else (film2.py stages, 62-75 s, stickers, meme sounds, check, publishing, AI label) stays as below.
Start each new episode from a copy of `episodes/en17.json` (the finished English example) and keep these episode fields:
- `"lang": "en"`: the voices stage speaks English (Chatterbox language en) and checks with English speech recognition; the subtitles are English only, larger.
- `"heroes": "heroes_en"`: the new looks. Boss: beige casual blazer over a black T-shirt, at a wooden desk with a laptop. Fox: orange zip hoodie over a white T-shirt.
  Donkey: light-blue denim shirt with a yellow ID lanyard, red glasses. All in a bright modern open-plan startup office (glass walls, plants).
  The faces are the SAME pictures as `heroes/` (only clothes and background were repainted with `repaint.py`), so talk2.py's face points still fit.
- `"music": "sitcom"`: `sitcom.py` writes an original comedy score (ukulele strums, pizzicato tiptoe, whistling, glockenspiel, tuba, sad trombone, ba-dum-tss) for the same moods as before.
  Never use existing songs.
- Shot text: `hi` = what is SPOKEN, in plain English (normal case, no CAPS words, no "?!", no stuttering); `en` = the subtitle (CAPS emphasis is fine); `ur` can be "".
  Jokes must work for an international audience (avoid rupees, biryani etc. unless explained). Narrator outro: "<lesson>! Follow us for more funny stories!".
- `act`: 1-3 small comic gestures per shot (times like fx: seconds, or VE / L expressions):
  `[{"g": "brow1", "t": 0.2, "d": "L-0.2"}, {"g": "tilt", "t": 0.3, "d": "L-0.3", "amt": -0.7}]`. Gestures:
  tilt (amt +-1), nod, no (head shake), brow (both eyebrows up: innocent/surprised), brow1 (one skeptical eyebrow), squint (suspicious),
  side (side-eye, amt +-1), shrug (shoulders up: "who knows?"), laugh (shoulders and head bounce, eyes squeezed), lean (head pushes toward camera: accusing),
  smug (chin up, half-closed eyes), sink (shoulders drop, head sinks: caught/defeated). Don't combine `shock` with `smug`. See en17.json for a full set.
- Pictures for cold opens / picture gags must show the NEW looks. Reuse `heroes_en/f.png` (or b/d) as a `still` with `zk`, or make new stills with these words:
  lion "beige casual blazer over a black t-shirt", fox "bright orange zip hoodie over a white t-shirt", donkey "light blue denim shirt, yellow lanyard with id badge, thin round red glasses",
  "bright modern open-plan startup office, glass walls, green plants". The old stills in `stills/` show the OLD suits: do not use them in English episodes.
- COVER / THUMBNAIL (owner 2026-12-15: thumbnails must be very good): give the episode a `"cover"` field and, AFTER `music` and `check`, run
  `python3 cover.py episodes/epNN.json`. It makes a bold cover (title in big Anton letters on a yellow band, the two main characters' faces with comic
  expressions from talk2, 2 emoji, red "LION BOSS" badge) and adds it as the last 0.6 s of `<slug>-final.mp4`; it prints COVER_OFFSET_MS.
  `"cover": {"text": ["WHO BROKE", "THE BOSS'S MUG?"], "top": "b", "bottom": "f", "emoji": ["☕", "😂"]}`: 2 short lines, a question or a shock,
  max ~16 letters per line; top/bottom = the two characters of the conflict; optional "act_b"/"act_f"/"act_d" to change the faces' expressions.
  LOOK at cover.png before publishing. Use COVER_OFFSET_MS as `thumbnailOffset` of the video asset in BOTH posts (TikTok uses it as the cover).
- HASHTAGS (owner 2026-12-15: hashtags must be very good on YouTube and TikTok). Few, relevant, mixed big + niche; never more than 8-10.
  TikTok text: hook line with emojis ("Who broke the Boss's favourite mug? ☕😂 ...") + one teaser line + "Lesson: ..." + a call to action
  ("Tag a friend who ALWAYS ... 👇") + `#lionboss #officehumor #funnyanimals #workmemes #comedyskit #relatable #fyp #foryoupage`
  (swap 1-2 topic tags per story, e.g. #excuses #mondaymood #wfh #salary #meetings). metadata {"tiktok":{"isAiGenerated":true,"title":"<cover question> 😂"}}.
  YouTube Short: title "<cover question> 😂🦁 #lionboss #funny #shorts" (max 100 characters), categoryId "23" (Comedy), privacy public, madeForKids false,
  isAiGenerated true; description = hook + lesson + call to action + "A short comedy made with AI pictures and AI voices. New Lion Boss episodes every day!"
  + `#shorts #officehumor #funnyanimals #lionboss #comedy #workmemes #relatable #funny` (YouTube shows the FIRST 3 above the title, so keep #shorts
  #officehumor #funnyanimals first). Upload the video with Buffer `upload_asset` (url = raw link) and attach it by id.
- YOUTUBE LIMIT (found 2026-12-15): Buffer lets this account schedule only ONE YouTube post per day (drafts with that day's date seem to count too).
  So the 13:00 episode goes to TikTok AND YouTube; the 21:00 episode goes to TikTok only (if YouTube says "maximum number of posts YouTube allows in a day",
  that is expected: post TikTok only and mention it in the summary, do not retry). English remakes on 2026-12-15: en17 (13:00 15 Dec), en18 (21:00 15 Dec, TikTok only),
  en19 (13:00 16 Dec), files `lion-boss-en-ep17-v2/18/19.mp4`, episodes `en17/en18/en19.json`. The Urdu posts they replaced were moved to Buffer drafts.
- File names stay `videos/lion-boss/lion-boss-epNN.mp4` with the next number from progress.json. Stories from IDEAS.md "Ideas" are fine; never repeat a Used one
  (ep17 was remade in English once as the sample: `lion-boss-en-ep17-v2.mp4` with cover, scheduled 2026-12-16 21:00).
- If the English voice check scores a line below .75, reword it in simpler words and redo that line only (delete raw/ID_* and vo/ID.wav).
- Slots (owner change 2026-12-14): Lion Boss is now 13:00 and 21:00 Asia/Riyadh; 09:00 belongs to Ahmed ki Kahani.
- To make NEW looks later: `repaint.py` keeps each head (cut out with rembg `isnet-general-use`, `pip install rembg`) and repaints clothes + background with RealVisXL
  (see the jobs in the 2026-12-15 commit message); LOOK at the results, reject human hands, doubled heads or halos.

- NEW CLOTHES EVERY EPISODE (owner 2026-12-15, late): "in every video clothes and getup should change". For each new episode make a NEW
  `heroes_epNN/` folder with repaint.py (from `heroes/` b/f/d, matte from rembg isnet-general-use with only_mask, 3 seeds each, ~5 min for 9) in
  outfits and a background not used before, LOOK at them (reject doubled heads, human hands, extra animals), set `"heroes": "heroes_epNN"`
  and use `heroes_epNN/f.png` for the cold open. Prompts that worked (ep20): "photo of an anthropomorphic lion with one big golden mane flowing onto his
  shoulders, wearing <clothes>, sitting at a wooden desk, both big furry golden lion paws with claws resting on the desk beside a laptop, animal paws
  not hands, <office>, photorealistic cinematic film still, sharp detailed fur" (without "paws not hands" the lion got human hands 2 of 3 times).
  Used looks: en17-19 beige blazer / orange hoodie / denim shirt (glass office); ep20 olive bomber jacket / mustard cardigan / green polo (red brick office).
- SIMPLE COVER (owner 2026-12-15, late): "no need to write on the cover, simple cover pic". Use `"cover": {"plain": true, "top": "b", "bottom": "f"}`:
  cover.py then makes just the two faces, no title band, no badge, no emoji. Still use COVER_OFFSET_MS as thumbnailOffset.

## 0. Is there something to do?
Buffer organization `6b0b061041bf8785cd4a4f9a`, TikTok channel `6b0b06dc8541f09ecbd59235`, YouTube channel `6b0b070f8541f09ecbd593ca`.
`list_posts` (scheduled + sent): find the next FREE 13:00/21:00 slot that is at least 3.5 hours away. If 3 or more future 13:00/21:00 TikTok posts already exist, stop, nothing to make.
Buffer allows at most 10 scheduled posts per channel.

## 1. Set up (about 15 min)
Branch `lion-pipeline` of QHAworld/qhaworld-videos, folder `lion/`. `cd lion; nohup ./setup.sh > /tmp/setup.log 2>&1 &` and wait for `SETUP OK`.
The machine has 2 cores and 8 GB of memory: run ONE stage at a time, in the background with nohup, and check the log every few minutes with short waiting commands (a foreground command may last at most 10 minutes). Do not end the session while a stage is running. Every stage continues where it stopped if you run it again. The cloud machine can restart in the middle: if a stage's process is gone and its log has no `STAGE ... OK`, start the same stage again at once. The episode is only finished when both Buffer posts show `scheduled`.

## 2-3. Make the film: STYLE 2 (owner's choice 2026-12-09, use this for every new episode)
The owner asked for funnier videos "like episode 7": desi music (dhol, dholak, shehnai, sitar, bansuri), meme sound effects,
TikTok edits (zoom punches, shakes, flashes, emoji stickers) and more jokes. `film2.py` makes them. Copy `episodes/ep07.json` (the finished example).
The three characters always use the same faces in `heroes/` (b lion, f fox, d donkey): they blink, move the head and talk with the voice.
Do NOT use the old stages images/clips/grid/preview/render (style 1) any more.

Story (62-75 s, 15-18 shots; owner 2026-12-10: every film must be LONGER than 1 minute, because TikTok only pays for videos over 1 minute): a hook in the first 2 s (a short silent "cold open" still is good), 5-6 escalating funny excuses or
jokes, a silent reaction shot, a twist, a picture gag, a final punchline, the narrator's lesson + "مزے دار کہانیوں کے لیے، ہمیں فالو کریں!".
Shot fields:
- `id`, `who` (b f d n), `hi` (Devanagari, spoken), `ur`, `en` as before; silent shots have no `hi` and `frames` (24 per second).
- `mood` (music): angry, sneaky, calm, innocent, punch (ends with ba-dum-tss), stare (silence), build (drum roll), shock, party, outro.
- Talking shots: optional `cam` [cx, cy, zoom at start, zoom at end] on the hero picture (defaults are fine; smaller zoom = closer),
  `dart`: 1 (eyes look left/right, for lies), `shock`: 1 (head sinks, ears drop). Narrator shots show the hero in `cast` (no lip movement).
- Picture gags: `still`: a picture file (`stills/...png` in the repo, or one you made with the `stills` stage), `zk` camera keys
  [[time, zoom (1 = whole picture), centre x 0-1, centre y 0-1], ...], `bob`: 22 for a walking step. Ready stills: `stills/fox_tiptoe.png`, `stills/fox_pajama.png`.
  New stills: add "stills": [{"name": "fox_rain", "prompt": "photo of an anthropomorphic red fox, green suit, white shirt, red tie, ...", "seeds": [801, 802, 803]}]
  to the episode, run the `stills` stage (~6 min), LOOK at stills.jpg, pick one (wrong animal, extra limbs or two heads = reject) and set `"still": "<workdir>/stills/<file>.png"`.
  Copy the picked picture into `stills/` of the repo so later episodes can use it again.
- `fx` (edits; times in seconds from the shot start, or expressions with VE = end of this shot's voice and L = shot length):
  {"type":"punch","t":..,"amt":.12,"d":.5} zoom punch, {"type":"shake","t":..,"d":.5,"amt":12}, {"type":"push","amt":.1} slow zoom,
  {"type":"flash","t":..}, {"type":"sticker","ch":"😂","t":..,"d":..,"x":900,"y":330,"size":200} emoji, {"type":"sticker","txt":"6:00 AM",...} text.
  Keep stickers in the top part (y 150-560), away from the faces' mouths and from the subtitles (y > 1000). 1 or 2 stickers per shot.
- `sfx` (meme sounds): [{"n": name, "at": time, "g": volume, "p": pan, "max": seconds}] with names whoosh, whooshdown, vineboom, vineboomsoft, honk,
  slide, slideup, bonk, boing, scratch, crickets, riser, ding, applause, kick, laugh, laughsmall, tick, tiptoe, meow, rooster, ohno
  (the last three are recordings in `sfx/`). Big laugh after each punchline, vineboom on a shock line, crickets in awkward silence.

Stages, one at a time in the background with nohup (python3 film2.py episodes/epNN.json <stage>, files in /home/claude/lionwork/<slug>/):
1. `voices` (~25 min) as before: check the scores, reword lines below .75.
2. `stills` only if the episode needs new pictures (~6 min), then LOOK and pick.
3. `talk` (~25 min) all shots. 4. `fx` (~5 min). 5. `finish` (~2 min, subtitles). 6. `music` (~1 min): desi score + voices + meme sounds,
   the film is `<slug>-final.mp4`. LOOK at final.jpg (stickers, faces, subtitles).
Length: `music` prints the length (FILM ... s). If it is under 62 s, add a joke shot (voices, talk, fx for the new shot, then finish, music again). Never publish a style 2 film under 62 s.
7. `check` (~2 min): speech recognition on the finished film. Every line should read "heard" .75 or better; if a line is buried, lower the
   sound effect that sits on it (`g`) and run `music` and `check` again.
To redo one shot: delete hdraw/ID.mp4 (and hd/ID.mp4), run `talk ID`, `fx ID`, then finish, music.
Publish `<slug>-final.mp4` (not `<slug>.mp4`, which has the old simple soundtrack).

## 4. Publish
1. Copy `<slug>-final.mp4` to branch `lion-boss`, `videos/lion-boss/lion-boss-epNN.mp4` (shallow clone, commit, push). The raw.githubusercontent.com link must return 200.
2. Buffer `create_post` for TikTok: schedulingType automatic, mode customScheduled, dueAt = slot with +03:00, text = Urdu hook + one English line + a question + hashtags (#lionboss #urdu #hindi #urdustory #funny #office #pakistan #QHAWorld #fyp #foryou), assets video url with metadata.thumbnailOffset, metadata {"tiktok":{"isAiGenerated":true}}.
3. The same for YouTube: metadata {"youtube":{"type":"short","title":"... #shorts" (max 100 characters),"categoryId":"1","privacy":"public","isAiGenerated":true,"madeForKids":false}}; the text also says "A short film made with AI pictures and AI voices."
4. Check both posts have status `scheduled` at the right time. Never use shareNow. Never post one episode twice.
5. Commit the episode file, IDEAS.md (move the story to Used) and progress.json to `lion-pipeline`.
If TikTok reports too many posts through the API: do not retry in a loop, tell the owner.

## Notes from earlier runs
- Buffer `upload_asset` fails with "requires additional permissions" (9 Dec 2026). `create_post` still accepts the link directly: assets [{"video":{"url":"https://raw.githubusercontent.com/..."}}].
- Ready stills also: `stills/fox_remote.png` (Fox in a chair with a remote), `stills/fox_fan.png` (Fox holding a woven hand fan) (ep08).
- A meme sound right on top of a short line can make the speech check fail (ep08 line 02 heard .15 with a ding on it): put the sound after the voice (`"at": "VE+0.05"`).
- Golden balloons in a donkey picture turn into golden horns: leave balloons out of donkey shots.
- If the camera tilts down and the mouth sinks, change `vseed` AND write "sits still" / "stands still" in `move`.
- A painting with the character's own name in the prompt turns into a portrait of that animal: for a painting alone use cast "n" and the word "nobody" (ep06).
- If a picture is good except for hands at the bottom, crop it (zoom in about 1.4x, keeping the top) with PIL and save it under the same im/ name before clips (ep06 shot 08).
- Ready stills also: `stills/fox_phone.png` (Fox laughing at a phone in an office chair), `stills/fox_cam.png` (Fox typing at a desk, wide eyes) (ep09). The model did not draw a wall camera for "security camera on the wall": a 📹 emoji sticker did the job.
- Emoji inside a text sticker ("txt": "LIVE 🔴") shows an empty box: put the emoji in its own sticker with "ch" (ep09).
- Ready stills also: `stills/fox_files.png` (Fox at a desk behind piles of paper files) (ep10). A ding + applause at the start of the outro line buried it (heard .65): put them at "VE+0.05".
- Ready stills also: `stills/wallet_floor.png` (a brown wallet alone on an office corridor floor, cast "n") (ep11). 18 shots with long lines came to 75.4 s: shortening the silent shots (frames) is the quickest trim.
- Ready stills also: `stills/fox_meeting.png` (Fox in a green suit standing by a whiteboard in a meeting room, both paws out) (ep12). A record-scratch at -0.08 on a short shock line buried its first words (heard .71): put it at -0.35 with g .1.
- Ready stills also: `stills/fox_door.png` (Fox in a green suit standing in an office glass doorway, holding the door) (ep13). 19 shots with 17 spoken lines came to 78.6 s: deleting a whole two-shot joke (no new rendering, just finish + music) is the cheapest fix; 17 shots came to 70.5 s.
- Ready stills also: `stills/new_boy.png` (a young lion in a plain beige shirt holding a tea cup in an office, the Boss's son) (ep14). One of three seeds came out as a human man: always check the animal. 18 shots with 16 lines came to 82.5 s by the estimate: work out the length from voices.json (dur + .12 + tail per line, frames/24 for silent shots) BEFORE talk and cut whole shots then; 16 shots came to 71.5 s.
- ep15 reused `stills/fox_cam.png` (no stills stage). A stutter line ("पू... पूरे") made the voice repeat "پووووو" (score .08): never start a line with a stuttered syllable; delete raw/ID_* and vo/ID.wav, reword, run `voices` again (only that line is redone). 16 shots with 14 lines came to 67.4 s. Avoid ZWJ emoji like 😮‍💨 in stickers.
- ep16 reused `stills/fox_meeting.png` for the cold open (no stills stage). 16 shots with 14 lines came to 75.4 s by the estimate: trimming tails (punch lines .7, last Boss line 1.0) and the silent shots to 36 frames gave 74.6 s. All lines heard .86 or better with sounds at "VE+0.05".
- ep17 reused `stills/fox_cam.png` for the cold open (no stills stage). 17 shots with 15 short lines came to 67.2 s (estimate matched the film exactly); all lines heard .84 or better with sounds at "VE+0.05".
- ep18 (2026-12-14) first run on the 13:00/21:00 slots: reused `stills/fox_pajama.png` for the cold open (no stills stage). 16 shots with 14 lines came to 68.8 s (estimate matched exactly); all lines heard .88 or better. Note: `list_posts` with a `status` filter returned nothing this run although posts were scheduled: list without the filter (or with dueAt) and read each post's status.
- ep19 (2026-12-15 run, slot 2026-12-16 13:00): reused `stills/fox_tiptoe.png` (cold open) and `stills/fox_files.png` (closing picture gag), no stills stage. Number words get written as digits by the speech check ("سات دس ستر" heard as "7 10 70", score .48): avoid sums and number words other than small ones the model writes as words. First draft of 16 shots with 13 lines came to 59.8 s by the estimate: one extra Donkey joke shot plus silent shots at 48 frames gave 65.3 s (estimate matched exactly). A centred emoji sticker (x 540, y 330) sits on the Boss's forehead: keep emoji stickers at x 880-900. All lines heard .82 or better. NOTE: this run started before the STYLE 3 (English) change was committed, so ep19 went out in Urdu style 2 (2026-12-16 13:00); the next episode should follow STYLE 3.
- ep20 Boss for a Day (2026-12-15 run, slot 2026-12-16 21:00, TikTok only: YouTube 1-a-day limit as expected): first episode with its own outfits (heroes_ep20) and a plain cover. 18 shots with 16 short lines came to 65.1 s (estimate exact; 65.7 s with cover). talk took only ~7 min. All lines heard .89 or better.
- ep21 Reply All (2026-12-16 run, slot 2026-12-17 13:00, TikTok + YouTube): heroes_ep21 = charcoal/navy corduroy jacket over white tee (lion), red plaid flannel (fox), navy cardigan (donkey), cozy wooden-beam loft office. Lion repaint: a turtleneck (no open shirt) gave a SECOND lion face on the chest in 5 of 6 seeds; an open jacket over a white t-shirt fixed it. Fox "standing ... jeans" gave a tiny human body: "waist-up ... broad shoulders, furry fox body" fixed it. Keep each prompt under 77 tokens (img.py prints TOO LONG and cuts the end). An Apple logo appeared on the laptop: removed with cv2.inpaint (no brands). Do not run repaint while setup.sh is still running (out of memory). 17 shots with 15 lines estimated 60.5 s: one extra Boss line (06b) + silent shots at 48 frames gave 64.2 s (estimate exact; 64.8 s with cover). All lines heard .91 or better. The `status` filter in list_posts again returned nothing; list with dueAt. Note: the 2026-12-16 21:00 episode (ep20) has a TikTok post only (YouTube 1-a-day limit).
- ep22 Secret Santa (2026-12-16 run, slot 2026-12-17 21:00, TikTok only: YouTube 1-a-day limit as expected): heroes_ep22 = open burgundy velvet blazer over white shirt (lion, seed 2202), cream cable-knit sweater holding a gift (fox, 2213), dark green snowflake sweater (donkey, 2223), cozy winter-party office with string lights and snowy windows. The lion prompt was 88 tokens (TOO LONG, end cut) but still fine. 19 shots with 17 lines estimated 74.9 s: silent shots at 40 frames and a few tails at .6/.8 gave 73.7 s (estimate exact; 74.7 s with cover). In the finished mix the speech check heard a line STARTING with "Fox, ..." / "And Fox..." as a swear word (.91; the dry voice was fine): reworded so "Fox" sits mid-line ("So tell me, Fox. Who...", "And this time, Fox, ...") and both heard 1.00. Avoid starting a line with a bare "Fox,".
- ep23 The Third Birthday (2026-12-17 run, slot 2026-12-18 13:00, TikTok + YouTube): heroes_ep23 = open light grey linen blazer over white shirt (lion, seed 2303), light pink polo with mint collar (fox, 2313), brown suede vest over light blue shirt (donkey, 2322), sunny pastel mint office with bookshelves. All 9 repaints were usable (lion prompt 90 tokens, cut, still fine). Matte: rembg isnet-general-use only_mask on heroes/b,f,d -> jobs [{img, who, p, seed, out, matte}], then `repaint.py jobs.json` and `repaint.py --dec jobs.json` (~6 min). 18 shots with 16 lines estimated 72.5 s (exact; 73.1 s with cover). All lines heard .93 or better. upload_asset with the raw url worked (status ready at once). Note: in this sandbox a single foreground command was cut at 2 minutes, so wait with sleeps under 2 min.
