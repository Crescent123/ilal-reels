# Hypothesis ledger — every idea we test, where, evidence, decision. Read before proposing anything (no circling back).
# status: active (being tested) · kept (adopted) · dropped (rejected) · parked (not enough data, revisit with a reason)
# Format: ## H<n> — <idea> | status | tested on | evidence | decision + date

## H1 — Woman of the family/house doing something secret beats other topics | kept | @_ilal_ 5–22 Nov (130 clips) | median 13.3K vs 3.9–5.8K, 44% 20K+ | adopted 23 Nov
## H2 — Twist / take / advice moments work | dropped | @_ilal_ | 0 of 26 reached 20K | dropped 23 Nov
## H3 — Question titles beat statements | kept | @_ilal_ | 5.8K vs 3.3K | adopted 23 Nov
## H4 — Fast open (zoom first 2 s) | kept | Exp1, 36 clips | skip 33 vs 37%, p=0.053 | adopted 23 Nov (free)
## H5 — Reveal + Hilal's take ending beats cliffhanger | dropped | Exp1, 36 clips | no effect | dropped 23 Nov
## H6 — Rubric v4 total predicts plays | dropped | backtest + forward | AUC 0.59, rho 0.03 | replaced by ws 24 Nov
## H7 — The woman's odd act aimed AT the narrator (+ "علاش" title) | kept | @_ilal_ 24–26 Nov | 24 h median since 24 Nov 12.5K, 44% over 20K (vs 3.3K / 6%); 546K top | adopted 26 Nov; refined by H12/H13
## H8 — Short 20–30 s beats long 44–54 s | active | both, alternating | 24 h to 26 Nov: short median 5.6K (n=9) vs long 14.0K (n=9), p=0.36. 27 Nov (both accounts, 24 h): short median 20.2K (n=16) vs long 11.8K (n=20), p=0.15 short>long — leaning short, not proven. 28 Nov all to date: short 7.25K (n=26) vs long 5.15K (n=28), p=0.26. 29 Nov: short 6.2K (n=26) vs long 4.0K (n=38), p=0.47 — the 328K/3 h clip of 29 Nov is LONG (46 s) | keep alternating to 25 each
## H9 — Winner stories keep producing hits when re-mined | active | @_ilal_ | 24–25 Nov: lCzehIOldVQ 91.8K/3 h, rO5a 52K, t_11y 22K | keep
## H10 — Clips narrated by a woman flop | parked | @_ilal_ + lab | Dguqml2SLtg 2 clips ~2.5K; lab 27 Nov test 3.8K/24 h; 28 Nov 4 tests 1.7–2.9K/3 h — 7 of 7 under 4K, leaning FLOP. 30 Nov verdict: 28 Nov tests at 24 h 5.8K, 4.1K, 2.4K, 1.9K — 8 tests median 3.3K = same as the lab's other clips (3.2K), but 0 hits (none ≥15K) | PARKED: not a ban, not worth testing more; makers make no H10 tests
## H11 — Instagram daily cap is above 9 for a trial account | active | @ilalstories ramp | starts 26 Nov at 9 | see tools/lab_state.json
## H12 — Clips centred on "my wife" / the narrator's girlfriend flop | kept | both accounts 25–26 Nov | 6 clips 1.7–3.1K (main 2.4K, 1.9K; lab 1.8K, 1.7K, 3.1K) + 23 Nov analysis (wife 5.8K); 28 Nov main 3 more ~2K; exception 16.3K lab (sister is the actor) | 29 Nov: hard filter POSTER c0
## H13 — A VISIBLE, physical suspicious act (changes clothes, cries, dresses up, comes close at night, asks for his Instagram) beats a vague one (brings chocolate, called me, looks at me) | active | both | 26 Nov: visible acts 546K, 85.9K, 49.6K/3 h, 28.9K/3 h (lab); vague 2.1–3.9K | ws +2 for visible from 26 Nov; confirm over 15 clips
## H14 — Winner score (ws) ranks clips within the day | dropped | @_ilal_ 24–26 Nov | rho −0.57 (n=13): ws 8 clips (wife/vague) flopped, ws 7 visible ones won | 26 Nov posts (old weights) rho −0.73 n=9 again → dropped 28 Nov: ws is only a ≥5 filter now; winner stories first, rest random
## H15 — Brother's wife (مرات خويا) doing something close/forbidden toward him is the strongest motif | active | both | hits 561K (lab), 357K, 233K, 130K (lab), 119K; scene-less versions 2.9K, 4.0K | makers mine every such moment; check 15 clips
## H16 — The lab (dead 46K account) can find hits for the main account | kept | lab 26 Nov | 4 of 9 over 15K at 24 h, top 561K; followers 46.2K → 52.4K in a day | lab→main approvals: up to 2 a day

## H17 — A "follow" end slide gets more followers than the YouTube end slide | active | lab only, from 2 Dec | — | makers: every 2nd lab-bound fresh clip built with "cta":"follow" in the build json (clip_meta "test":"H17", "cta":"follow"); compare per-clip profile_activity / follows (Upload-Post post-analytics, metrics profile_activity breakdown action_type) and lab followers/day vs the 7 days before; 5 days, then verdict
## H18 — Stories where a woman STAYS/SLEEPS in the house and does something secret or aimed at the narrator are our top format | active | both | t_11yIcRc8M (sister's friend sleeping over) 1.26M + 271K + 129K in one day; brother's wife at home (H15) 623K, 233K, 178K, 160K | makers pick these stories first (RUNBOOK) and test new ones on the lab
