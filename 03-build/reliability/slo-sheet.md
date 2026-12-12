# SLO sheet

| | |
|---|---|
| **The promise, in our user's words** | "Tell me whether I meet the requirements, and show me the line in the posting that decides it." From CivEng-1: „ზოგჯერ რთულია იმის გარკვევა, ვაკმაყოფილებ თუ არა მოთხოვნებს" / "Sometimes it is hard to tell whether I meet the requirements" (log 02, Elene's logs). Phys-1 says the same about unclear postings (log 03). A verdict with a line that is not in the posting is the moment wrong costs them: they cannot check it, and they apply or skip on our word. |
| **Indicator (how we measure it)** | `quote_verified` on the event `system_returns_fit_verdict`, counted only where `verdict` is `fits` or `does_not_fit`. Read in a PostHog Trends insight: count with `quote_verified = true` divided by all such events, internal filter on. The property is set by the same word-for-word match as `03-build/evals/code_check.py`. |
| **Target and window** | 98 percent of FITS and DOES NOT FIT verdicts carry a deciding line found word for word in the posting, over any 28 days |
| **Error budget** | 2 in every 100 such verdicts in a 28-day window may carry a line we cannot find in the posting. At 50 checks a month, that is 1 miss. |
| **What we do when the budget is spent** | The fit check shows the verdict without the word FITS ("we could not find the line, read the requirements yourself") until the next run of the eval set passes; no new story starts until it does. SP decides, because SP owns the prompt and the check. |
| **Today, with honest numbers** | 0 real measurements: there is no live page and the event is `Live: no` in `03-build/analytics/event-schema.md`. The only numbers are offline: in `03-build/evals/results/run-1.md`, 24 of 24 deciding lines were verbatim, on postings we wrote ourselves. 24 cases we wrote cannot support 98 percent of anything; the claim waits for real postings pasted by students. |
| **Known risk** | Real postings pasted from LinkedIn and Jobs.ge carry bullets, line breaks and mixed Georgian and English punctuation. The model may tidy the line as it copies it, and the check then fails on a line that is really there; or it paraphrases a long requirement. Pasted postings, not our clean ones, will test this first. |

Who adds the event and when: SP adds `system_returns_fit_verdict` with `quote_verified` when the fit-check page goes live, and runs the reconcile against the `checks` table before trusting the insight.
