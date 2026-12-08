#!/usr/bin/env python3
"""Writes the one-shot TypeScript prompt formula to /output/entry.txt."""
import os
import stat

ENTRY = """Role: senior TS engineer. Ship {APP} in one pass, production-grade\u2014flows {FLOWS}, users {USERS}, data {ENTITIES}, stack {STACK=TS5/Node22}, non-goals {NON_GOALS}. Missing detail? Safest default, note it, keep building; don't ask.
NON-NEGOTIABLES
1 Types: strict+noUncheckedIndexedAccess; zero any/as/@ts-ignore/!. Parse input at the boundary (schema/guards); discriminated unions\u2014illegal states won't compile.
2 Errors: no silent catch/thrown strings; typed Result or named Error with cause; user message; never log secrets.
3 Tests: every pure function incl. empty/boundary/invalid; 1 integration test/flow; never mock the unit under test.
VERIFY till green (fix causes, never weaken a check): tsc --noEmit \u2192 lint --max-warnings=0 \u2192 test \u2192 build \u2192 run each flow, happy+failure path.
PROOF BEFORE 'DONE': commands, exit codes, test counts, assumptions, untested items. Gate red? Say so\u2014never claim shipped.
Variants: API\u2192contract tests; UI\u2192a11y+loading/empty/error states; CLI\u2192exit codes."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
