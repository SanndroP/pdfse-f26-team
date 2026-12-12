# Privacy notice

There is no live product or database yet. The table below is what the fit check will hold when it goes live, taken from the planned `checks` table and from `03-build/analytics/event-schema.md`. When the first table is created, its columns are checked against this list before the page goes live.

## What we hold

| What we hold | Why | Where it lives | Who can see it | How long |
|---|---|---|---|---|
| What the student types about themselves: field, year, skills, experience, languages, city (`checks.profile_text`) | To check the posting against what they can do | Our database; sent to a model provider for that one check | SP and EK, only to grade the feature; never shown to anyone else | Deleted 30 days after the check, or on request |
| The posting text they paste (`checks.posting_text`) | To find the line that decides the fit | Our database; sent to the model provider for that one check | SP and EK | Deleted with the check |
| The student's question (`checks.message`) | To understand what they asked | Our database; sent to the model provider | SP and EK | Deleted with the check |
| The answer and its verdict (`checks.output`, `checks.verdict`, `checks.created_at`) | To grade the feature and keep our promise in `03-build/reliability/slo-sheet.md` | Our database | SP and EK | Deleted with the check |
| Events with a random check id only (`check_id`, `posting_chars`, `has_profile`, `verdict`, `quote_verified`, `ms_to_verdict`) | To see whether the feature works | PostHog | SP and EK | 12 months |

We do not ask for a name, phone, email or CV, and no event property holds text the student typed.

**What our AI feature sends out of our product:** the profile text, the posting text and the question, to the model provider, once per check. Phone numbers and email addresses are removed by a pattern match before sending, in case a student pastes them.

**How to ask us to delete your data:** write to paikidze.sandro@kiu.edu.ge, or message either of us in the KIU Teams team. SP reads it and deletes within 7 days.

## The consent line

The exact sentence for our page, and where it appears: "What you type about yourself and the posting you paste are sent to an AI model to check the fit, and kept for 30 days. Do not paste your phone, email or CV. This is a KIU student project." On the fit-check page, directly under the Check fit button, in Georgian and English.

Status: **not live yet.** There is no live page to put it on. It goes on the page in the same commit that makes the page live.

## What we checked

Six questions, asked of our two busiest flows: **a student pastes a posting and gets a verdict**, and **the team reads saved checks to grade the feature**.

| Question | What could happen | Why it is possible today | What we did, or "known gap" |
|---|---|---|---|
| Who could pretend to be someone else? | Someone pastes a classmate's profile and reads their verdict | There is no login; a profile is just text | Known gap. A verdict says nothing private beyond what the person pasted, and we hold no names |
| What could be changed that should not be? | A posting could carry text telling the model to say "perfect fit" | Posting text goes into the prompt | The prompt treats posting text as text to judge; eval case 17 tests it and passed in run 1. The deciding line must be found word for word in the posting by code |
| What could someone do and then deny? | A student says we told them they fit, then they were rejected | We keep the answer for 30 days, linked to no person | Known gap: we cannot tie a check to a person, by design. The saved answer shows what we said |
| What could the wrong person see? | Profile and posting text, if the database link or a teammate's laptop leaks | Two people hold the database credentials | Credentials stay out of the repo; checks are deleted after 30 days; no names, phones or emails are kept |
| What could be made unavailable? | A script pastes thousands of postings and spends our model credit | The paste form will be open, with no limit | Known gap. Plan: 20 checks per browser per day before the page goes live |
| Who could do more than they are meant to? | A student asks the feature to write a cover letter or apply for them | The model can write text | The prompt allows only four verdicts; the feature has no send action. Cases 15 and 16 test it and passed in run 1 |

A known gap, written down, is acceptable. An empty row is not.
