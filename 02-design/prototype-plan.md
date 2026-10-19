# Prototype Plan

From `01-discovery/problem-statement.md`. The thing being tested is whether a searching student will narrow a list by a criterion they can say out loud. A CV generator is not in this plan. No log asked for help writing one.

## 1. The riskiest assumption

> We assume that a 4th-year KIU student who is already searching will narrow a short list of real internships to the ones that fit them, using a criterion they name themselves, and will stop using an unfiltered list.

**Why this one is riskiest:** Logs 01 and 03 wish for clearer criteria only after being asked for a solution. Log 02 never says that. No log shows someone leaving LinkedIn or completing a filter. No log yet of the behavior. That is why we test it.

## 2. The one action

> A 4th-year KIU student who is already searching can sort a stack of internship cards into "fits me" and "does not fit," and say the rule they used.

## 3. Fidelity

| Choice (paper / clickable / coded) | Why it is the cheapest thing that can kill the assumption in section 1 | Tool | Time we will spend |
|---|---|---|---|
| paper | Eight cards with a real title, a city, and one requirement line are enough to see whether they can state a rule and sort. A coded list cannot kill the assumption any earlier. | paper cards | one hour to write the cards, ten minutes per tester |

## 4. Screens, each traced to evidence

| Screen | What the tester does on it | The log or problem-statement sentence that earns it |
|---|---|---|
| 1 | Looks at eight internship cards and sorts them into fits / does not fit | Problem statement sentence 2: the stuck moment is during the search, while offers are still a list (01, 02, 03). |
| 2 | Says the rule they used, in their words, without a menu of filters handed to them | "ვაკანსიების გაფილტვრა და ჩემი უნარების შესაბამისი პოზიციების მოძიება არც ისე მარტივია." (02, 03). Saba's "უფრო გასაგები კრიტერიუმებით" (01). |
| 3 | Points at the one card they would open next, and says why | Problem statement sentence 5: the current list does not make the fit simple (01, 02, 03). |

**Will not appear, even if a tool generates it:**
- A CV or resume editor. Saba mentions a resume once, inside a wish (01). Gabi and Luka never do (02, 03).
- A skills quiz, an account, a chat, or a generated application.

## 5. The test that can fail

Write this before the first session, and do not edit it after.

- **Task, read aloud to the tester, word for word:** "These cards are internships. Sort them into ones that fit you and ones that do not. Then tell me the rule you used. You have three minutes."
- **Success looks like:** Within three minutes they place every card on one side and they say a rule a listener could apply to a new card ("it asks for management," "it is in Kutaisi," "it wants Python").
- **Failure looks like:** They ask what the cards are missing before they sort. Or they finish the sort and cannot say a rule. Or they say they would rather open LinkedIn.
- **Decision rule:** Out of 5 testers, 3 or more failures kills this assumption. The next plan is to watch their own last LinkedIn or Jobsge search, not to add features to the cards.
- **Our prediction of the first thing a tester gets wrong:** They will not name a rule. They will say the card is "interesting" or "not for me" and will not say what they checked.

## 6. Five testers

People from the ICP who are not on this team. Code names only. At least 2 have not been interviewed yet. Those two are not booked.

| Code name | From log, or new | Who on the team books them |
|---|---|---|
| Saba | log 01 | SP |
| Gabi | log 02 | SP |
| Luka | log 03 | SP |
| not booked | new, 4th-year KIU, already searching | SP |
| not booked | new, 4th-year KIU, already searching | SP |
