# Prototype Plan

## 1. The riskiest assumption

> We assume that a student who reads a posting asking for experience they do not have will apply anyway, once they see which of the requirements their own university projects already cover.

**Why this one is riskiest:** Logs 02 and 03 say students cannot tell whether they qualify and find it hard to decide whether applying is worth it. No log shows what they do once the gap is made clear. If they still do not apply, gathering openings in one place does not help them. That is why we test it.

## 2. The one action

> A student can open one posting, mark which requirements their own projects or courses cover, and decide to apply or not.

## 3. Fidelity

| Choice | Why it is the cheapest thing that can kill the assumption | Tool | Time |
|---|---|---|---|
| Clickable, laptop-sized | The test is about reading a real posting next to their own work and making a decision. Paper cannot show a real posting side by side; code adds nothing the test needs. | An AI prototyping tool or Figma, shared as a link | One evening |

## 4. Screens, each traced to evidence

| Screen | What the tester does on it | What earns it |
|---|---|---|
| 1. A list of openings for students in their field | Picks one posting | Openings scattered across sites (01, 02, 03) |
| 2. One posting, requirements as a checklist | Ticks each requirement their projects or courses cover | Cannot tell whether they qualify (02, 03) |
| 3. Their match | Sees which requirements are covered and which are not | "Hard to decide whether applying is worth it" (03) |
| 4. Apply or skip | Chooses one | The one action, section 2 |

**Will not appear, even if a tool generates it:** skill quizzes, an AI CV writer, GitHub import, employer accounts, payments, chat. No log asked for any of them.

## 5. The test that can fail

- **Task, read aloud:** "Here is an internship in your field that asks for experience. Show me how you would decide whether to apply."
- **Success looks like:** within 3 minutes they tick at least two requirements against their own projects and choose apply or skip without asking us what to do.
- **Failure looks like:** they say "I don't have experience" and stop without ticking anything; they ask us whether they qualify; they leave the screen to search another site; they skip every posting regardless of what they ticked.
- **Decision rule:** if 3 or more of 5 testers fail, the assumption is weakened and we go back to interviews on why students skip postings, before building anything.
- **Our prediction of the first thing a tester gets wrong:** skipping the checklist and judging only by the "experience required" line.

## 6. Five testers

| Code name | From log, or new | Books them |
|---|---|---|
| CivEng-1 | log 02 | EK |
| Phys-1 | log 03 | EK |
| Mgmt-1 | log 01 | EK |
| New-1 | new, introduced by a past interviewee | EK |
| New-2 | new, KIU classmate searching this year | SP |
