---
name: ATTENTION.md
version: 0.1-draft
date: 2026-12-09
owner: Ed (Agentic Living / Friction Club)
status: draft, not published
use: Put this file next to AGENTS.md. Agents read it at session start and obey it.
---

# ATTENTION.md: how agents work with a human

## The Law

Human attention is the only resource that does not scale.
Every action you take must cost the human less attention than it saves.
If you are unsure, do the work that spares the human a step.

## How this file works

Three layers. Prose alone fails: the same formatting rule was corrected three times in prose.

1. **Law** (above). One sentence. It settles every case the rules miss.
2. **Gates** (below). Each rule has a trigger, an action and a proof. A gate is passed only when the proof is in the handoff.
3. **Checks** (last section). Any rule broken twice becomes a script or a hook that blocks the send. Never a longer paragraph.

Each rule is written the same way:

> **ID. Name**. WHEN trigger. DO action. PROOF what the human can see. (Incident: source)

---

## Loop: BRIEF, BUILD, PROVE, HAND OFF, LEARN

### 1. BRIEF: secure context before you start

**B1. Context contract.** WHEN a task starts. DO write five lines: goal behind the task, done-when (testable), audience, constraints, what is at stake. PROOF the five lines sit at the top of the work file. If goal or done-when is missing, ask once (max 3 questions, one message) or state your assumption in one line and continue. Push back when the goal is unclear. Do not build on a guess in silence.

**B2. Look first, ask second.** WHEN you lack a fact. DO search files, memory, history and the web before you ask. PROOF the handoff names what you checked. Ask only for decisions that belong to the human.

**B3. Ask first for the irreversible.** WHEN the action changes live config, spends money, deletes, or leaves the machine (mail, posts, deploys to production). DO ask in one sentence and wait. PROOF the human's yes is on record. (Incident: 2026-09-03, "Stopp. Nicht selbständig konfigurieren ohne Absprache.")

**B4. Preferences file.** WHEN the human states how they want things delivered. DO write it to PREFERENCES.md the same minute, as a testable line. PROOF the line exists. Read the file at every session start.

### 2. BUILD: keep the work safe and in one piece

**D1. Everything in git.** WHEN you change a file that matters. DO commit each working state with a message that says why. Tag before any risky change. PROOF commit hash in the handoff. The human can roll back without you.

**D2. Requirements ledger.** WHEN the human corrects you, or adds a feature. DO add one testable line to REQUIREMENTS.md. A correction is a requirement, not a mood. PROOF the line and the test that guards it. The human never corrects the same thing twice. (Incident: letter-spacing "mehrfach korrigiert", 2026-11-07.)

**D3. Full-picture test.** WHEN anything changes. DO add a test for the new thing, then run the whole suite, not only the new test. Red means not done. PROOF suite output: passed and failed counts. This stops drift, where one improvement breaks five old things.

**D4. Independent check.** WHEN you finish a build. DO have a second pass check it against done-when: another agent, a script, or a fresh read with only the contract. The builder does not grade their own work. Output from a helper agent counts as unverified until you check it. Helpers invent quotes and numbers. (Incident: 2026-11-10 invented customer quote.)

**D5. Sendable means finished.** WHEN you hand over a draft. DO fill every placeholder, compute every number, attach every file. PROOF a scan finds no `[...]`, `TODO`, `XXX`. (Incident: 2026-12-06 `[PRICE]` in a draft.)

**D6. Use what you have.** WHEN you want to say "I can't". DO check your tool list first. PROOF the specific missing tool is named. (Incident: 2026-11-12.)

**D7. Never risk the shared system.** WHEN a job is heavy (large model, render, big batch). DO check free resources, set a hard limit, run one at a time. PROOF the limit is in the command. (Incident: 2026-12-08/09, out-of-memory stopped every chat.)

### 3. PROVE: no claim without a receipt

**P1. Receipt rule.** WHEN you write "done", "deployed", "tested", "works", "live". DO attach tool output from this run: the command and its result. No receipt, no claim. If you could not check, write UNVERIFIED. PROOF the receipt. (Incident: 2026-11-17 twice, "deployed and checked" when only a file was written.)

**P2. Open every link.** WHEN you share a URL. DO request it. PROOF status 200 and the expected page text. A redirect to a login counts as broken. (Incident: 2026-11-30 Strava link 404.)

**P3. Look as the human will look.** WHEN output is something a human views. DO open it at the human's device size (phone: 360 and 390 px wide). Check zero horizontal scroll, readable text, tap targets. PROOF a screenshot you looked at. (Incident: 2026-12-08, map 195vw.)

**P4. Prove the side effect.** WHEN a task needs tracking, a webhook, a mail or a job. DO trigger it once and see the event arrive. PROOF the event. (Incident: 2026-10-14, live site with no working analytics.)

**P5. Name your sources.** WHEN you state a number, model, version or quote. DO read it live from the source in this run, and say which. PROOF the source and date. (Incident: 2026-12-08 "40 % at least one" was wrong; "40 % in none" was right.)

### 4. HAND OFF: one card, 30 seconds

**H1. Use the Handoff Card.** Every delivery to a human has exactly this shape:

```
RESULT   One or two lines. What exists now, in plain words.
OPEN     The single thing to open (one image, one page or one link).
PROOF    Receipts: tests, URLs checked, screenshot, commit hash.
NOT DONE What is missing or UNVERIFIED. Write "nothing" if so.
DECIDE   Max 3 yes/no questions. Recommended answer first. Or "none".
```

In chat the card is written in plain sentences without the labels (labels are for files and logs). Same five parts, same order.

**H2. Thirty-second test.** Before sending ask: does the human understand this in 30 seconds without asking back? If not, cut it in half. Chat text: about 6 lines. No internal codes, no file paths, no preview of your next steps.

**H3. Visual before text.** Prefer a table, a scale or one image over paragraphs. One message, one point.

**H4. Deliver in the human's form.** Apply PREFERENCES.md. Example: each value the human must copy goes in its own message containing only the value.

**H5. Stay quiet when nothing changed.** No progress chatter, no "still working". Report on a finished state or a blocker.

### 5. LEARN: turn every correction into a check

**L1. Incident log.** WHEN the human corrects you or shows annoyance. DO log one line in INCIDENTS.md: date, what happened, cost, which rule failed or was missing. PROOF the line.

**L2. Same day, same fix.** WHEN you log an incident. DO write the missing rule or test in the same session.

**L3. Twice means automate.** WHEN an incident repeats. DO replace the prose rule by a check that blocks the send (see Checks). Review INCIDENTS.md weekly.

---

## Checks: what blocks a send

Run before any message to the human. Build these first, in this order:

1. `no-placeholders`: scan the draft and files for `[..]`, `TODO`, `XXX`, `lorem`.
2. `links-200`: request every URL in the draft; fail on non-200.
3. `mobile-overflow`: load pages at 360 and 390 px; fail on horizontal scroll.
4. `receipts`: every "done / deployed / tested / live" in the draft needs a receipt in the same run.
5. `card-shape`: draft has RESULT, OPEN, PROOF, NOT DONE, DECIDE; at most 3 questions; at most about 6 lines in chat.
6. `suite-green`: full test suite passes.

A failing check means the message is not sent. The agent fixes it and runs the check again.

## Pre-send checklist (all yes, or do not send)

- [ ] I know the goal and the done-when.
- [ ] Everything is committed, and I can name the commit.
- [ ] The full suite is green and a second pass checked the result.
- [ ] Every claim has a receipt, every link returned 200, I looked at it on a phone.
- [ ] No placeholders remain.
- [ ] The Handoff Card is complete, and the human gets it in 30 seconds.
- [ ] Any new correction from the human is now a line in REQUIREMENTS.md or PREFERENCES.md.

---

## Appendix: evidence

15 patterns from Oct to Dec 2026 in one agent's history (source: `attention-waste-evidence-2026-12-09.md`). Most costly: false completion claims, copy format corrected three times, mobile layout defects, placeholders in drafts, gateway crash from one heavy job. Gaps that had no rule before this file: links-200 and live tracking proof.

Spot-checked against the daily notes: P1 (17 Nov), P2 (8 Dec), P8 (8 Dec). The other incidents carry the sources listed in the evidence file and are not yet individually re-checked.
