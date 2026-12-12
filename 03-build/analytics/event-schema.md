# Event Schema

Only the fit-check events exist in this file so far. We have no live product, so nothing is `Live` and nothing exists in PostHog yet. The north star and the rest of the journey are still to be written by the team.

## Events

| Step | Event (actor_verb_object) | Fired by | Properties | Owner | Live |
|---|---|---|---|---|---|
| Activation (precursor) | `student_pastes_posting` | student (browser, after the server accepts the text) | check_id, posting_chars, has_profile | SP | no: no live page yet |
| Activation | `system_returns_fit_verdict` | system (server, after the model answers and `code_check` runs on the answer) | check_id, verdict (fits, does_not_fit, cannot_tell, out_of_scope), quote_verified (true when the deciding line is found word for word in the posting), ms_to_verdict | SP | no: no live page yet |
| Feedback | `student_marks_verdict_wrong` | student (browser) | check_id, verdict | EK | no: no live page yet |

No property holds a name, phone, email, profile text or posting text. `check_id` is a random id, not linked to a person.
