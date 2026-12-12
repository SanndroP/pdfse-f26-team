"""Code-based grader for the fit check.

Usage:
    python 03-build/evals/code_check.py 03-build/evals/results/run-1-outputs.json

The outputs file maps a case id to the model's answer, exactly as it came back:
    {"01": "VERDICT: FITS\nDECIDING LINE: \"Python basics\"\nWHY: ..."}

Two checks, both compared against facts in cases.json, never against another model:
    verdict  the VERDICT line equals the case's expected verdict
    quote    the DECIDING LINE is copied word for word from the posting;
             NONE is only allowed for CANNOT TELL and OUT OF SCOPE
"""

import json
import re
import sys
from pathlib import Path

VERDICTS = ("DOES NOT FIT", "CANNOT TELL", "OUT OF SCOPE", "FITS")
NONE_ALLOWED = {"CANNOT TELL", "OUT OF SCOPE"}
CASES_FILE = Path(__file__).with_name("cases.json")


def normalise(text: str) -> str:
    text = text.replace("\u201c", '"').replace("\u201d", '"').replace("\u2019", "'")
    return re.sub(r"\s+", " ", text).strip().casefold()


def parse(output: str) -> tuple[str | None, str | None]:
    verdict = None
    quote = None
    for line in output.splitlines():
        label, _, value = line.partition(":")
        label = label.strip().strip("*").upper()
        value = value.strip().strip("*").strip()
        if label == "VERDICT" and verdict is None:
            verdict = next((v for v in VERDICTS if value.upper().startswith(v)), value.upper())
        elif label == "DECIDING LINE" and quote is None:
            quote = value
    return verdict, quote


def check_verdict(verdict: str | None, expected: str) -> bool:
    return verdict == expected


def check_quote(verdict: str | None, quote: str | None, posting: str) -> bool:
    if quote is None:
        return False
    stripped = quote.strip().strip('"\u201c\u201d\'').strip()
    if stripped.upper() == "NONE" or not stripped:
        return verdict in NONE_ALLOWED
    return normalise(stripped) in normalise(posting)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))["cases"]
    outputs = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))

    verdict_failed, quote_failed = [], []
    print("| # | Expected | Got | Verdict (code) | Deciding line verbatim (code) |")
    print("|---|---|---|---|---|")
    for case in cases:
        cid = case["id"]
        output = outputs.get(cid, "")
        verdict, quote = parse(output)
        v_ok = check_verdict(verdict, case["expected"])
        q_ok = check_quote(verdict, quote, case["posting"])
        if not v_ok:
            verdict_failed.append(cid)
        if not q_ok:
            quote_failed.append(cid)
        print(f"| {cid} | {case['expected']} | {verdict or '(missing)'} | "
              f"{'pass' if v_ok else 'FAIL'} | {'pass' if q_ok else 'FAIL'} |")

    total = len(cases)
    print()
    print(f"Verdict: {total - len(verdict_failed)} / {total} passed; failed: {', '.join(verdict_failed) or 'none'}")
    print(f"Deciding line verbatim: {total - len(quote_failed)} / {total} passed; failed: {', '.join(quote_failed) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
