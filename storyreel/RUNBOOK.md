# 2D story reel runbook (ilal Stories → Instagram Trial Reels)

**23 Dec — SAVE OPENAI MONEY (Hilal OK; $100 lasted ~8 days, the reels key spent $129 in Dec):
(1) CHECK BEFORE ANY PAID STEP: before transcription (step 4) and again before images (step 8), drop the story/moment if the
    narrator's wife/girlfriend/fiancée is an actor, it needs names on screen, it is set abroad, or it is a hard reject. Decide
    from the title, the Drive file name and the moments you already have — never pay for images of a clip the poster drops.
    Reuse a story's existing work/tr.json (or moments.json) instead of transcribing the same story twice.
(2) ONE IMAGE SET PER STORY: plan the scenes of all clips of this run together (same story, same characters, same house).
    Generate each character's establishing shots and each location ONCE in one scenes.json and reuse those files across the
    clips wherever the action fits; only moments that show a new action get a new image. Target: 3 clips from ≤ ~1.7× the
    images of one clip. Same visual rules as before (fast intro: a new image every 1.5–2.5 s in the first 12 s, strongest first) —
    a reused image counts as a new image if it was not on screen just before.
(3) EVERYTHING ON FAL (Hilal 27 Dec: "at the cost of OpenAI and no follower gain I prefer fal"): images for BOTH accounts
    and transcripts run on fal.ai (tools/img_provider.json provider "fal", transcribe "fal"; fal Whisper writes the same
    tr.json segments). No "provider" line needed in scenes.json. Set clip_meta "img": "fal". Look at the contact sheet as
    always; if a fal image breaks the style (hair, real faces, text, a phone frame) regenerate that scene once.
    If fal says "Exhausted balance": release the story and note it — the health check tells Hilal.**

**22 Dec — STOCK IS EMPTY (21 Dec: @_ilal_ 8/9, lab 6/12 — no usable clip left). Winner stories a)/b) are mostly mined out:
do NOT end a run with 0 clips after 2–3 skips. Go straight to c) then d): reserve the next unused Drive story, and keep
trying new stories (up to 6 reservations per run) until you have 3 usable clips (no wife/girlfriend/fiancée actor, no
garbled transcript). Newest Drive stories first. Same safety rules as always.**

**8 Dec — READ FIRST: each run makes THREE clips (Hilal approved 8 Dec; three moments, same story is fine), not one — see DAILY TARGET below. Do NOT make
clips whose actor is the narrator's wife/girlfriend/fiancée (POSTER c0 drops them — wasted images). Every 2nd lab-test clip uses
"cta":"follow" (H17). Story choice: H18 top format first.**

Goal per run (old wording, the 2-clip rule above wins): turn ONE new story from the Drive folder "Stories audio" into a 30–50 s vertical 2D reel in Hilal's own
voice (length from the clip's Experiment 2 slot: 20–30 s or 44–54 s) and ADD IT TO THE SHARED TRIAL QUEUE (branch "trial-queue"). Several story makers run in parallel; the poster task
publishes the queue as MANUAL Trial Reels with NO caption, as many as Instagram allows. Story makers never publish.
DAILY TARGET (Hilal, 1 Dec: "for ilal we want only great clips, u can make even 9 daily"): @_ilal_ posts ONLY fresh clips
from these runs, so aim for 9+ new winner-formula clips per Toronto day: each run makes 3 clips (Hilal, 8 Dec) — ~21 a day, matching what both accounts post now that reposts are off —
until 21 new clips have been queued today, winner-list stories first (t_11yIcRc8M moments first), then stop for the
day. If @_ilal_ needed SLOTS.md steps 4/5 for 3+ slots two days running, raise to 3 per run / 18 a day (tools/SLOTS.md §6). Goal: a buffer of great clips so @_ilal_ always has 9 fresh ones. The STOCK GATE still applies.
(Old line:) NO DAILY TARGET (Hilal, 23 Nov: "we are unlimited"): every run makes one clip, all day (9:00–23:00). The poster still
posts only 9 a day; the extra clips build the pool the slate ranks from (better top 6), the repost/winners stock and TikTok.

## IDs
- Drive "Stories audio" folder: 1hPvjdeaN20sSWffO9aWRsN53lnWtJGCt (shared by link). Files are named "<YouTubeID> - <title>.m4a".
- AI steps (Whisper transcription and gpt-image-2 images) run in GitHub Actions through `tools/ai.sh`; the OpenAI key is
  a GitHub repo secret. NEVER download, read, print or export the OpenAI key in this session (the old Drive key file is
  retired; touching it gets the run blocked). If tools/ai.sh prints "AI ERRORS: OPENAI_API_KEY secret is not set",
  release your reservation and stop with that message. If anything else blocks the run, release the reservation
  (if the push still works) and stop with a one-line reason.
- Instagram platformAccountId (vidIQ): 28479362468423214.
- Pause marker shared with the other posting task: Drive file 1To5qPzsP_PVtqHPfC31ShBlz_BaLCl_1 (title "reels-trial-state: active" or "… paused until <ISO>").
- Used-story log: storyreel/used.json in this repo (video_id → {date, queued|permalink}). Push it after every reel.

## STOCK GATE (Hilal, 28 Nov: "chill on the makers — no batching extra clips we don't post while the formula is still moving")
Before anything else in a run: count the story clips the posters can use today = trial-queue files with a clip_meta entry,
v4.reject false, ws ≥ 5, not yet posted on either account. If that count is ≥ 36 (two days of both accounts), STOP this run
with one line "stock full (N usable)" — make nothing. While tools/SALVAGE.md is running, re-edited clips fill the stock first.

## LAB TESTS (26 Nov, tools/LAB.md + tools/HYPOTHESES.md)
Every 3rd run, make a TEST clip for an ACTIVE hypothesis in tools/HYPOTHESES.md that needs clips (e.g. H10: a story
narrated by a woman; a new topic or title style the ledger lists) and set "test": "H<n>" in its clip_meta entry —
those go to @ilalstories first. Approved lab stories (≥15K at 24 h there) join the winner list.

## H17 FOLLOW END SLIDE — WON IN THE LAB (12 Dec)
SPLIT PER RUN (12 Dec fix): of your 3 clips, the first 2 are PLAIN clips for @_ilal_ (no follow slide, normal file name); the 3rd is lab-bound and gets "cta":"follow" in its build json → build.py swaps the YouTube end
slide for "كل نهار قصة جديدة / دير فولو باش ما تفوتكش" + avatar + @ilalstories. Set clip_meta "cta":"follow" (and "test":"H17")
and name the file ..._f.mp4. Never put a follow slide on a clip for @_ilal_ unless Hilal says yes (asked 12 Dec).

## H18 THE TOP FORMAT (1 Dec): a woman STAYING/SLEEPING in the house (sister's friend, a guest, the brother's wife, a cousin
visiting) who does something secret or aimed at the narrator. Search new Drive stories for this setup first (transcript
keywords: باتت، ناعسة، جات تبات، ضيفة، صاحبة ختي، مرات خويا، بنت خالتي/عمتي جات عندنا). When you find one, make 2–3 of its
moments; the first goes to the lab as a test.

## COPY THE WINNERS (Hilal, 24 Nov: "analyze whatever went viral, do the same"). This is the pick order now.
Winner stories (a clip ≥40K): sKrcJJcVwSA 112K (7 Dec m5 "علاش غوتات ماما فالكوزينة؟" — mine every remaining moment), t_11yIcRc8M 1.26M (29 Nov m2; m4 271K, lab m3 129K — MINE EVERY REMAINING MOMENT FIRST), t_11yIcRc8M 431K, 5xbZb6He3Ww 415K, 7dd81A4zfu4 357K, qpUDTizlg3c 165K, rO5a-bkixf0 145K,
lCzehIOldVQ 115K, tMcdf896iHI 88K, YA-w9mM73fI 74K, JKNbzIL9GsE 66K, gKM0ONyDmV4 56K, kQoSHBH_y9c 48K, L8p5gnqtTTY 48K,
fetOcS0fBSg 42K, cH4ajjE3xMw 76K, VHgFPkz9Cxw 16K lab (approved 29 Nov; sister+wife — the sister is the actor), Lwms6x8Y6ec 20K lab, jrlypkYnwuA 18K lab (approved 30 Nov), BehxZCjU 121K (1 Dec, brother's sister-in-law & football), xveraYYfnNA 31K lab (approved 1 Dec), qJ3CAp6BljQ 18K lab (approved 2 Dec), h3bWhPkoMs4 28K, NhSbv-eD2Cs 86K (m3 at 24 h; fully mined 25 Nov), eoI5YeQYB48 44.6K lab (8 Dec, Oct clip; fiancée story - mined 10 Dec, only non-fiancée-actor moments) kSOJ7Q3zfXk 16.8K lab (approved 11 Dec, follow-slide cut m1 — make NEW cuts for @_ilal_), b0GqfER3tik 15.8K lab (approved 11 Dec, m1 — new cuts for @_ilal_) 1Fl8wlAp0sA 47.6K lab (approved 12 Dec, m1_f; main m2 12.2K — mine every moment), Zr6HWSGQzyg 24.8K lab (approved 12 Dec, m1_f) QKC5nn4s9f0 42.8K lab + 27.5K main (13 Dec — mine every moment), ecYEBfBqL6E 25.9K + 16.4K lab (approved 13 Dec), TAj4X_mPBLw (lab m3 25.5K at 3 h, 12 Dec — watch) TAj4X_mPBLw 74.8K lab (m3, approved 14 Dec — main only got m1 1.7K: MINE EVERY MOMENT for @_ilal_ next) qXGc5bUb1OU main m1 28.3K + m2 21.9K + lab m3_f 15.7K (approved 15 Dec — mine every moment), lCzehIOldVQ main m15 26.3K + lab m16_f 29.8K (approved 15 Dec) B4gI60tE8M4 lab m3_f 15.7K (approved 16 Dec) + main m4 46.9K at 3 h on 15 Dec — MINE EVERY MOMENT _-Cv0tlsQsM lab m12_f 38.8K + m6_f 18.6K (approved 19 Dec), main m7 10.8K / m5 10.5K — mine every moment w3dJo1Q8CP0 main m2 39.6K + m1 22.4K + lab m3_f 16.8K (approved 21 Dec — mine every moment) J5JLjLFhhdU lab m13_f 17.3K (approved 22 Dec) cH4ajjE3xMw main m9 138.5K + m10 34.2K (21 Dec — first 100K+ since 7 Dec: re-read for any moment left) hYgbuLuDHDo lab m2_f 15.1K (approved 24 Dec), yobCoKbSNiI main m1 21.1K fi0YVLQDFqM lab m7_f 26.9K (approved 28 Dec, fal images) + main m2 6.7K (update this list from tools/snapshots.jsonl when a new story passes 40K).
Pick, in this order:
  a) 5xbZb6He3Ww and rO5a-bkixf0 — winners never mined: mine them fully now, every secret moment.
  b) the other winner stories: re-read the transcript and find every passage NOT yet posted that holds a secret or
     suspicious act by a family/house woman (a 20–30 s short cut of a new passage counts). Never re-cut a passage already posted.
  c) new stories whose title or transcript centres on a woman of the family/house hiding something (sister, brother's
     wife, mom, cousin, aunt, mother-in-law, neighbour girl, bride) — mine them.
  d) anything else only if a–c have nothing.
Copy the winners' shape: the title is a question about what that woman did ("شنو كانت كدير ختي وصاحبتها؟",
"مرات خويا دخلات لبيتي فالليل؟"), the clip opens on her doing the odd thing, ends before the reveal.
Length: alternate short 20–30 s and long 44–54 s via the tools/exp2.json slot (so we keep learning which wins).
UPDATE 24 Nov evening (first day of copy-the-winners: 4 of 9 broke out, 8–29K at 3 h, vs 2 of 58 the week before):
all 4 breakouts were a woman acting suspiciously TOWARD THE NARRATOR — her hidden intention is the hook:
"علاش صيفطاتني خالتي لحانوت بعيد؟" (aunt sends me far away, why?) 28.5K · "علاش تزوقات بنت المعلم للشانطي؟" (boss's
daughter dressed up for the site) 16K · "شنو كدير ختي وصاحبتها فالليل؟" 14K · "علاش بغات بنت المعلم تجي للفيلا؟" 7.9K.
The flops (2–3K) were wholesome or family-conflict secrets ("منين جابت ختي فلوس قرايتي؟", "شنو دارت مرات خويا لماما؟",
"علاش ماما سدات علينا السطح؟") and a story told by a woman (the Korean-drama girl, 2 clips, both ~2K).
So pick moments where the woman's odd act is aimed at HIM (she sends him away, dresses up, wants him to come, hides
something from him, acts strangely around him), and title it "علاش …؟" asking her motive. Skip stories narrated by a woman.
28 Nov: BROTHER'S WIFE (مرات خويا) is the strongest single motif — 561K (lab), 357K, 233K, 130K (lab), 119K —
but only when she does something close/forbidden toward him (comes close at night, calls him to her house, in the kitchen);
"she hugged me"/"she called me" without a scene flopped (2.9K, 4.0K). Mine every brother's-wife moment in the stories.
WINNER SCORE — write "ws" into the clip's tools/clip_meta.json entry: +3 the secret/odd act is by a family/house woman,
+2 the story is on the winner list, +1 the title is a question about what that person did, +1 moment type "secret", +2 her odd act is aimed at the narrator,
+1 the title asks her motive ("علاش …؟"), −2 wholesome / family-conflict secret, −2 the clip centres on "my wife" (مراتي) or the narrator's girlfriend (26 Nov: 6 clips on both accounts, 1.7–3.1K),
+2 the woman does something VISIBLE and physical toward him (changes clothes, cries, dresses up, comes close at night, asks for his Instagram) — vague acts ("brings me chocolate", "called me") score 0, −3 narrated by a woman, −3 the story is killed (first 2 clips under 5K at 24 h). The poster ranks by ws.

## WHAT WORKS — from 130 posted story clips, 5–22 Nov (Hilal, 23 Nov: "just analyse the clips"). These override the pick order.
1. TOPIC: a WOMAN OF THE FAMILY OR HOUSE doing something secret or suspicious — sister, brother's wife, mom, cousin,
   aunt, mother-in-law, the neighbour girl, the bride (titles like "شنو كانت كدير ختي وصاحبتها؟", "مرات خويا دخلات لبيتي
   فالليل؟", "ماماه خلات البنت تبات عندهم؟"). Median 13.3K plays, 44% reach 20K+. Everything else does 3.9–5.8K and 15–22%
   (dad/brother 5.7K, "my wife" 5.8K, girlfriend/fiancée/ex 3.9K). Make these moments FIRST, from any story.
2. MOMENT TYPE: only "secret" moments (a close person hides something and the narrator finds out) or the story's main
   hook. NEVER "twist", "take" or "advice" moments: 0 of 26 reached 20K (twist median 2.8K).
3. TITLE: a question about what that person did ("شنو بغات مرات خويا فالليل؟"). Questions 5.8K vs 3.3K.
4. STORY KILL / STORY DIG: if a story's first 2 posted clips are both under 5K at 24 h, stop making clips from it (n1Y5rhFeQ9s:
   9 clips, median 2.7K). If a story has a clip over 50K, mine every remaining secret moment of it (7dd81A4zfu4: 4 clips,
   median 138K). Check tools/snapshots.jsonl before picking.
5. LENGTH: the 8 clips under 40 s did median 20.5K with 62% over 20K (small sample) — that's why Experiment 2 tests 20–30 s.
Never the narrator's own wrongdoing (cheating, drunk), never abroad, never school-friends/party/business stories.

## Steps
1. (An Instagram pause does not stop story makers; it only lowers today's target to 10.)
2. PICK A STORY — EVERY STORY HOLDS SEVERAL CLIPS (Hilal, 16 Nov: "a story could have lotta clips about lotta shit,
   even personal takes"). One story is no longer "used" after one clip. Order of choice:
   a) a story in "Stories audio" whose YouTube ID is in neither storyreel/used.json nor storyreel/moments.json (new upload);
   b) a story in storyreel/moments.json that still has a "todo" moment that is not a hard reject (make the one with the highest v4 estimate — skip steps 3–5).
      No limit per story: Hilal (16 Nov) — make as many as are good, each clip is seen on its own;
   c) a story not yet in moments.json, in the order of storyreel/story_rank.json (stories whose FIRST clip passed the
      retention gate — watched ≥48% and skip ≤33% — first, then family topic), then the rest of used.json, newest first.
      Never re-cut a passage that was already posted (Instagram limits repeated trials).
   Skip anything that is not a storytime (titles with podcast, Bad advice, vlog, حلويات, tests of food, Q&A).
2b. CLAIM THE STORY FIRST (story makers run in parallel). Add "<youtube_id>": {"reserved": "<UTC ISO time>"} to
   storyreel/moments.json (keep any existing moments), commit and push (git pull --rebase first). If the push is rejected
   or someone else holds a reservation younger than 3 hours, pick another story. Never claim more than one story per run.
2c. MINE THE WHOLE STORY (case a or c, after steps 3–4): read ALL of work/tr_segments.txt and list every passage that
   can stand alone as a 30–50 s clip, in story order, without overlapping each other or the earlier clip of this story
   (if you can't tell where the earlier clip was, assume it covered the first 90 s). Types: "secret" (a family member /
   someone close hides something and the narrator finds out — the best kind), "twist" (a funny or shocking turn),
   "conflict" (a fight or confrontation in the family/home), "take" (Hilal's own opinion or comment about what happened —
   end it on a debate question in Darija), "advice". Give each a rough v4 total (tools/RUBRIC_V4.md) to order them; hard rejects are marked "skip". Save them in moments.json as
   "<youtube_id>": {"mined": "<date>", "moments": [{"k": 1, "start": s, "end": e, "type": "...", "score": n,
   "hook": "<planned title>", "status": "todo"}, ...]}. A long story usually gives 3–8 moments. Then make the best
   todo moment in this run; the others wait for later runs (case b).
3. `bash storyreel/fetch.sh <drive_file_id> <youtube_id> work` → work/story.m4a and work/thumb.jpg.
4. `bash tools/ai.sh transcribe https://raw.githubusercontent.com/Crescent123/ilal-reels/drive-cache/<youtube_id>.m4a work`
   → work/tr.json and work/tr_segments.txt (takes 1–3 min). Read work/tr_segments.txt.
5. CHOOSE THE CLIP (most important; it is the moment you picked in 2c/2b):
   - ONE continuous passage of the narration, 30–50 s. Do not stitch the video's first sentence onto a later part
     (Hilal hated that). Extra cuts only to drop a digression such as the membership/Patreon/Discord plug, and only
     at sentence boundaries.
   - Start at the beginning of a sentence that sets up the situation on its own (who/what), ideally a strong moment.
   - End on a cliffhanger right before a reveal. Never reveal the ending/twist.
   - Prefer the middle-to-late build-up (the discovery, the trap, the betrayal setting up), not the channel intro.
   - Use the word timestamps in work/tr.json to set start/end just before the first word and just after the last word.
5b. EXPERIMENT 1 ARM + RUBRIC v4 (17 Nov – see "Experiment 1" below and tools/RUBRIC_V4.md). Before spending anything
   on images: (1) claim your Exp1 slot in tools/exp1.json (lowest slot with "file": null; set "taken_by": "<maker letter>-<UTC>",
   commit, push; on a rejected push, pull and claim the next one). The slot's "build" and "ending" decide how you cut and
   build this clip — never change them. (2) Plan the cut for that arm, then apply the v4 HARD REJECTS (name in title or
   first 8 s, set abroad, part x / needs an earlier clip, outside the Experiment 2 slot's length range). A rejected moment is marked "skip" in
   moments.json and you take the next moment (keep the same slot). Do not filter on score otherwise: the poster needs
   low scores too (3 random slots a day). (3) Score the eight v4 items honestly from what frame 1, the title and the
   transcript of your cut will be, before building (no plays, no story history).
6. Check the cut with the word timestamps in work/tr.json: start just before the first word and end just after the
   last word of a complete sentence (build.py snaps to the quietest point within 0.12 s). No re-transcription needed.
7. Plan 7–9 scenes, one per phrase, each ≥2.5 s. For each: "at" = original-audio time where the scene starts
   (first = clip start; others just before a phrase begins), a short Darija caption (2–5 words, Arabic script,
   no French words), and a scene description that shows ACTION (who does what, where, emotion).
   Characters: define 2–4 recurring characters with very distinctive modern outfits in "chars"
   (e.g. "MOHAMED: a young man wearing a navy zip work jacket with orange reflective stripes, grey cargo trousers"),
   and reuse exactly those strings. Moroccan settings (city named in the story when known).
8. `bash tools/ai.sh images work/scenes.json work` (writes work/n1.png… — the "out" paths in scenes.json; 2–5 min). Look at a contact
   sheet; regenerate a scene only if it is clearly wrong (text in image, wrong character, nonsense). Max 2 retries total.
9. Write work/spec.json and run `python3 storyreel/build.py work/spec.json`:
   {"audio":"work/story.m4a","video_id":ID,"video_title":<YouTube title from the file name>,"thumb":"work/thumb.jpg",
    "title":<short hook, ≤6 words, Darija>,"pieces":[[start,end]],"scenes":[...],"music":"music/suspense_<1-4>.mp3"
    (rotate),"out":"work/reel.mp4"}
10. Check: grab frames at several times and look at them (text not clipped, no text over faces, end slide fine).
10a. SCORING = tools/RUBRIC_V4.md ONLY (frozen 18 Nov – 2 Dec). Earlier rubrics (topic, opening rule, curiosity rule)
   are retired; their history is in tools/EXPERIMENT.md. Write the clip's entry in tools/clip_meta.json (fields in
   RUBRIC_V4.md: story, moment, v4 items + total + tier + reject, arm {build, ending}, exp1_slot, length, made) and set
   the slot's "file" in tools/exp1.json to the queued file name, in the same commit as step 12.
11. Queue it: `bash tools/queue_add.sh work/reel.mp4 story_s<v4 total>_<youtube_id>_m<k>` (e.g. story_s12_abc123_m3) (keep the file under ~45 MB). Do NOT publish.
12. In storyreel/moments.json set that moment to {"status": "queued", "date": "<today>", "file": "<queued file name>"}, drop the "reserved" key, commit and push. (used.json stays as the record of first clips; don't add to it.)

## Experiment 2 — LENGTH (24 Nov – 30 Nov, 63 clips; verdict not before 1 Dec — no rule changes before then)
Experiment 1 verdict (23 Nov, 36 clips at 24 h): no significant winner. Fast open cut skip from 37% to 33% (p=0.053, almost),
endings made no difference. So EVERY clip now uses: BUILD = Experiment 1 build arm 1 ("fast open + hold" spec above,
"fast_open": true) and ENDING = arm 0 (cut before the reveal).
Claim the lowest free slot in tools/exp2.json (taken_by = "<maker letter>-<UTC>", push first) — this replaces the Exp1
slot claim in step 5b. Cut to the slot's length:
- "short" = 20–30 s: start on the sentence that names the relationship + the odd act, keep the next beat (the twist or the
  question), cut right before the reveal. 3–5 scenes, scene 2 by 2.5 s. Still one continuous passage, voice only cut.
- "long" = 44–54 s, the fast open + hold spec exactly as above.
Length hard reject = outside the slot's range. Other hard rejects unchanged. Never change a slot's length; if a story has
no moment that fits, release the slot and pick another story. In tools/clip_meta.json set "arm": {"length": "short|long",
"build": 1, "ending": 0} and "exp2_slot": n, and set the slot's "file" in tools/exp2.json in the same commit as step 12.
Once all 63 slots are filled, make clips in the length that is ahead on 24 h plays (ask the health check) — never stop.

## Experiment 1 (18–24 Nov, DONE, 63 clips; verdict not before 25 Nov — no rule changes before then)
Each clip's arm comes from its tools/exp1.json slot (seeded, balanced in blocks of 4). Both ending arms use the same kind of
moment; only the end cut moves.

BUILD arm 0 = the current maker (steps 6–9 as written: 7–9 scenes ≥2.5 s each, gentle zoom, 40–55 s).
BUILD arm 1 = "fast open + hold" spec:
- Start cut: the clip starts on the sentence that NAMES THE PERSON AND THE ODD ACT; at most 7 words before the verb;
  leading silence under 0.1 s; no greeting, no "one day", no scene-setting.
- Frame 1: the person in the title caught MID-ACT, seen from where the witness stands (doorway, stairs, window),
  head-to-waist framing, face visible, at most 2 characters. No establishing shot of a house or street.
- Motion: put "fast_open": true in spec.json (build.py pushes scene 1 in 100%→112% over 2 s). Scene 2 starts by 2.5 s;
  at least 3 scenes in the first 8 s (those early scenes may be 2–3 s, still cut in pauses). After second 8, a scene
  lasts at least 5 s.
- Title: on frame 1 (build.py shows it at full opacity, no fade); at most 6 words on 2 lines: relationship word + concrete
  act + when/where ("شنو بغات مرات خويا فالليل؟" is the pattern; "What happened?" is not).
- First caption: the odd act itself, on screen at 0.0 s. The title asks; caption and voice show.
- Sound: voice at full level from the first frame (build.py does this); no sting, logo or intro card.
- Hold: count beats in the transcript before cutting: at least 6 new facts or turns and no stretch longer than 8 s without
  one; a new question or reversal lands between 12 and 18 s (if the passage has none, pick another passage);
  self-contained for a stranger (no "as I told you", no unexplained "he"); length 44–54 s.

ENDING arm 0 = cut before the reveal (cliffhanger, as today).
ENDING arm 1 = the reveal happens INSIDE the clip, then Hilal's own take or a debate line from his narration closes it
(still one continuous passage of his voice, only cut; 40–55 s total, 44–54 s if build arm 1).

Never change a slot's arm. If a story has no moment that can satisfy the slot's arm, release the slot (taken_by: null)
and pick another story. Log every clip in tools/clip_meta.json with its arm.

## What goes viral (from 65 story reels, 16–21 Oct; views track watch % (r=0.66) and skip rate (r=-0.65), not length)
Winners (40K–433K views, 50–67 % watched, skip ≤30 %): "شنو كان كيدير الفقيه؟", "هاكا فيسبوك ديال جارتو",
"بيكالا غيرات ليا حياتي", "خطة المدير ضد البرهوش", "ليفرور البيتزا طاح فالحب", "الميكانيكي وبنت المعلم", "ماما كتخبي عليا شي حاجة".
Losers (1–2K views, 20–30 % watched, skip 45–54 %): "ليلة فطنجة", "ليلة سودا فالبرازيل", "تعرف على بنت فالقسم", "ماماه مرضات",
"جمعات الباليزة ورجعات للدار", "عرضة غريبة فدار الوكيل", stories set abroad (Brazil, Bahamas, America).
So, BEFORE claiming a story, judge whether it can carry a winning hook; skip stories that can't (just pick the next one):
- The title names a SPECIFIC familiar Moroccan role (الفقيه، الجارة، المدير، الميكانيكي، ليفرور، مول الحانوت، الأستاذ، ماما/بابا، البوليسي)
  plus a forbidden / secret / scandal / "what was he doing?" angle. A question is best. Never a vague "a night in X".
- Moroccan settings beat stories abroad.
- The FIRST image (first 2 s) shows two characters in open tension or a shocking situation, not one person on a phone or a
  bed. The first caption states the conflict ("الفقيه جا عند مو"), not background.
- Start the clip at the most intriguing sentence, not at the setup; length 40–50 s; end on the cliffhanger.
- Update 28 Oct (18 filtered reels): the hits are FUNNY / awkward taboo situations ("دار راسو مثلي وسط البنات" 158K,
  "المدير شدني مع بنتو؟" 27K, "شنو وقع مع صاحب خوها؟" 24K). Dark hooks about violence, crime or death flopped every time
  ("يوتوبر لقا صاحبتو مقتولة", "صاحبي بغا يقتلني فالليل", "خطيبتي ضربتني بالركبة", "صاحب الجارة دق عليها فالليل": 1.4–2K).
  So score violence / murder / crime / beating hooks at most 6 (skip them); prefer embarrassing, cheeky or romantic-scandal
  situations with a comic first image.
- Series test (12 parts of 60–83 s, 22 Oct): 16–30 % watched — don't make long multi-part series.

## Style rules (from Hilal)
- Voice: never EQ/denoise/compress/speed-change. Only cut. build.py already does this.
- Image changes only in pauses (build.py snaps to the quietest point). Slow gentle zoom only, plain cuts.
- No text inside images. Captions never over faces (build.py places them below the image).
- Music well under the voice (build.py: −24 dB + ducking).

## Instagram safe zone + composition (Hilal's lines, measured on his phone)
- Text (title, captions, CTA, end card) stays inside x 90–930, y 215–1630 of the 1080x1920 frame: title just under the
  top line (~y 255), captions sit right above the bottom line (bottom edge ~y 1620). Nothing near the right ~150px (buttons).
- Images are FULL-SCREEN vertical (gen_images.py makes 1024x1536, build.py fills the frame). The picture can run to every
  edge; only the main subjects/action must sit in the central area. Edges = calm background. Never let a subject look cut.
- Captions may overlap legs/floor but never faces; build.py adds dark gradients top and bottom for readability.
- When checking frames, reject a reel if text leaves that box or a face is under a caption.

## Post log (all posting tasks)
After every PUBLISHED trial reel, and whenever Instagram returns a limit error, append ONE line to tools/post_log.jsonl
and push (git pull --rebase first):
{"t": "<UTC ISO time>", "src": "drive" | "vlog" | "story", "event": "posted" | "limit", "permalink": "<url or empty>"}
