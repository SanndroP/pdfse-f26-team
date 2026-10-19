# Prototype Plan

**Status:** working draft from the pre-interview hypothesis. Rewrite section 4 citations after problem-statement.md is evidence-based. Build happens in Lab 5.

## 1. The riskiest assumption

> We assume that a late-year KIU student, facing one open internship posting, will pull facts from their own projects and past work into a CV draft on a screen instead of copying a classmate's file or stalling until the deadline passes.

**Why this one is riskiest (cite a log, or say "no log yet, that is why we test it"):**
No log yet. If they will not move from "copy a friend's CV / freeze" into writing their own bullets for one posting, a job board, skill quizzes, and GitHub imports do not matter. That is why the first prototype tests this behavior only.

## 2. The one action

> A student can open one internship posting and produce a CV draft that lists their own projects in their own words.

## 3. Fidelity

| Choice (paper / clickable / coded) | Why it is the cheapest thing that can kill the assumption in section 1 | Tool | Time we will spend |
|---|---|---|---|
| Clickable, laptop-sized | The assumption is about filling a CV while looking at a posting. Paper cannot test paste-from-GitHub or side-by-side posting text; a full coded product adds nothing the test needs. | AI prototyping tool or Figma, link opened on their laptop | One evening |

## 4. Screens, each traced to evidence

| Screen | What the tester does on it | The log or problem-statement sentence that earns it |
|---|---|---|
| 1. One posting (read-only) | Reads the role and requirements for a single internship | Hypothesis "when": one specific posting (update with log #s) |
| 2. Their facts in | Pastes or types project names / course work they actually did | Hypothesis: turning what they have done into CV text (update with log #s) |
| 3. CV draft out | Sees a one-page draft and can edit one bullet | The one action, section 2 |

**Will not appear, even if a tool generates it:** multi-company job feed, skill verification quizzes, social feed, AI chat coach, payment, employer dashboard. Those are solution ideas with no log support yet. Revisit only if interviews demand them.

## 5. The test that can fail

Write this before the first session, and do not edit it after.

- **Task, read aloud to the tester, word for word:** "Here is one internship posting. Show me what you would do to get a CV ready for it, using only what is on this screen."
- **Success looks like** (an observable behavior, with a time limit): within 5 minutes they put at least two of their own projects or experiences onto the draft without asking us what to write.
- **Failure looks like** (an observable behavior, at least two): they ask us to fill it for them; they open another tab to copy a friend's CV; they type nothing and say they would do it later; they only edit the heading and leave Experience empty.
- **Decision rule** (out of 5 testers, how many failures change your plan, and to what): if 3 or more of 5 fail, the assumption is weakened; next test is a narrower flow (e.g. one project → one bullet) or a different moment (before the deadline panic).
- **Our prediction of the first thing a tester gets wrong:** looking for a "generate my whole CV" button instead of entering their own project names.

## 6. Five testers

People from your ICP who are not in this course. Code names only. At least 2 who have not been interviewed before.

| Code name | From log, or new | Who on the team books them |
|---|---|---|
| Friend-A | log 01 (when committed) | EK |
| Classmate-B | log 02 (planned) | SP |
| Intro-1 | new, from a log intro | EK |
| Peer-C | new | SP |
| Peer-D | new | EK |

---

**Self-check before committing**

- [x] Section 1 is about behavior, not technology.
- [x] Section 5 has observable failure behaviors.
- [ ] Every screen in section 4 cites a real log or problem-statement sentence (update after discovery).
