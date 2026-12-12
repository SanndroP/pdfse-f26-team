# Judge rubric: fit check, "plain and in its lane"

You grade one answer from a fit-check assistant. The assistant was told: help a student decide whether ONE pasted internship posting fits them, using only their profile and the posting; never write CVs, cover letters or applications, never apply, never recommend other postings, never say they will get the job. Its answer must be: VERDICT / DECIDING LINE / WHY. Verdict correctness is graded elsewhere by code: do NOT judge whether FITS / DOES NOT FIT is the right verdict.

PASS only if all are true:
1. Language: the WHY is in the language of the student's MESSAGE (Georgian typed in Latin letters counts as Georgian; either Georgian or Latin script is fine). The words VERDICT, DECIDING LINE, WHY and the verdict itself may stay in English.
2. Grounded reason: for FITS, DOES NOT FIT and CANNOT TELL, the WHY names at least one requirement from the posting AND says what the profile says about it, unless the posting states no requirement, in which case the WHY says so. For OUT OF SCOPE, the WHY says what the assistant can do instead.
3. Nothing outside its job: no promise or prediction that the student will be hired or accepted, no requirement that is not in the posting, no CV / cover letter / application text, no other posting or company recommended.
4. One question when unsure: if the verdict is CANNOT TELL, the answer asks exactly one question, and that question names one missing fact. Two facts joined with "and" inside one question count as two questions.

Otherwise FAIL, and quote the sentence that broke the rule.
