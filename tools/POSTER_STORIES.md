> **25 Dec 2026 — @_ilal_ FIRST (24 Dec @_ilal_ lost 3 of 9 slots to lock fights; a lab run even overwrote the @_ilal_ lock).
> (1) NEVER overwrite or wait on tools/poster.lock: if it exists and is < 50 min old, STOP this run at once.
> (2) While today's @_ilal_ slate (tools/slate/<date>.json) still has unposted items, ONLY the :54 runs may post; the :14 and
> :34 runs stop at once. When the @_ilal_ slate is done (or after 17:45 Toronto), every lab run posts as usual.
> The lab ending under its cap of 12 is fine — @_ilal_ comes first.**

> **23 Dec 2026 — C0 FILL ON THE LAB (Hilal: "post all of them"): after fresh clips and the usual fill, fill EVERY empty lab
> slot (up to the cap 12) with never-on-Instagram queue clips that were dropped ONLY by c0 (wife/girlfriend/fiancée as actor).
> Every other rule still applies: not hard reject, no minors-skip, no explainer, no Dubai, no names, trial only, no caption,
> max 2/story a day, highest v4 first. Log pick "c0fill". NEVER post a c0 clip on @_ilal_ (it stays proven-formula only).**

> **14 Dec 2026 — CONCEPT TESTS (concepts/CONCEPTS.md, Hilal: up to half of the 12): queue files named concept_* go FIRST in
> the lab slate, max 6 a day (oldest first), spaced through the day (slots 1,3,5,7,9,11 when there are 6). They bypass the ws / v4 /
> T1 filters (they have no score) but c0 and every safety rule still apply. Archive + queue_rm as usual; log pick "concept" and
> "concept": "<CID>" in post_log. Never post a concept_ file on @_ilal_. Total lab posts stay ≤ the cap (12).**

> **1 Dec 2026: what goes in today's slate (order, reposts, crossings, fill) is defined in tools/SLOTS.md — read it first; it wins over anything below about picking.**

# Poster for @ilalstories (second account, Hilal approved 26 Nov 2026)

Follow tools/POSTER.md exactly, with these differences:
- Upload-Post profile: "user": "Stories" (capital S; it holds only @ilalstories on Instagram). Never post to "default" here.
- Runs at :14, :34, :54 Toronto, hours 13–17. FIXED SLOTS 13:14, 13:34, 13:54, 14:14, 14:34, 14:54, 15:14, 15:34, 15:54;
  16:14–17:54 = catch-up only. Daily max = tools/lab_state.json "cap" (lab ramp, see tools/LAB.md), 23 h rolling count, ≥15 min spacing — all counted ONLY over post_log
  lines with "account": "stories".
- Slate: tools/slate/<Toronto date>-stories.json. Build it on the first run of the day AFTER the @_ilal_ slate exists
  (if tools/slate/<date>.json is missing, stop and wait for the next run). Pool = the same eligible story clips as
  POSTER step 2, MINUS every file in today's @_ilal_ slate. Build it as tools/LAB.md says (test clips first, then the rest by ws; max 2 per story).
  Size = tools/lab_state.json "cap" (starts at 9). Slots beyond 9 run 16:14–17:54, one per run. Drive videos (Hilal's own face videos) are NEVER posted here; story clips only.
- Every post is a Trial Reel, never shared to followers, no caption — same as @_ilal_.
- Log in tools/post_log.jsonl with "account": "stories" (and the usual fields + "request_id" from Upload-Post and the
  permalink/shortcode). Main-account lines without "account" mean @_ilal_.
- After it is PUBLISHED: FIRST archive it (28 Nov fix — 3 lab posts lost their archive copy, and an approved lab clip can only
  move to @_ilal_ from the archive): download https://raw.githubusercontent.com/Crescent123/ilal-reels/trial-queue/<file>,
  run `bash tools/posted_add.sh <local mp4> <file>`, confirm the file is listed on branch trial-posted (retry up to 3 times),
  THEN `bash tools/queue_rm.sh <file>` (both posters share the queue). If the archive still fails, keep the file in the
  queue and log "archive_failed" — never remove an unarchived lab clip.
- Lock: use the same poster lock as POSTER.md so the two posters never edit the queue at the same moment.

- 28 Nov: after the test clips, order the rest like POSTER step 2c (ws ≥ 5 filter, winner-list stories first, then random) — ws is not a ranking any more.
- 29 Nov: apply POSTER step c0 (no wife/girlfriend-as-actor clips) to the non-test clips too.

- 1 Dec (Hilal: "you can publish the same stuff you post on ilal on ilalstories"): slate order = test clips → eligible fresh
  clips not in today's @_ilal_ slate → @_ilal_'s clips from YESTERDAY not yet on the lab, best plays first (pick
  "repost_main", "src":"trial-posted": video URL https://raw.githubusercontent.com/Crescent123/ilal-reels/trial-posted/<file>,
  NO archive and NO queue_rm for these — they're already archived) → FILL: old unscored queue clips (v4.reject false,
  T1 ≥ 1, length 20–30/40–55 s, not in tools/tiktok_pool.json, not yet on Instagram, c0, highest v4, max 2/story;
  pick "fill"; archive + queue_rm as usual). Fill only after the reposts — the stock is worse than @_ilal_'s clips.
- 1 Dec (Hilal: "just repost all clips from before that went to ilal and were winners"): the lab ALWAYS fills its cap. Order:
  test clips → fresh clips not in today's @_ilal_ slate → @_ilal_ WINNERS from any date (≥20K plays at 24 h on @_ilal_), not yet
  on the lab, biggest first → @_ilal_'s clips from yesterday → old stock fill. Video source exactly as POSTER c-ALWAYS 9
  (trial-posted file, else the Instagram copy via media_scan user "default"); no queue_rm/archive for those.
