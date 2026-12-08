#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Paste-ready formula: role, hard type-safety rules, file layout,
error handling, tests, and a verification loop with proof before
"done". Placeholders [APP], [GOAL], [STACK], [FEATURES] make it
reusable across projects. Gate: 1-1000 chars in /output/entry.txt.
"""
import os
from pathlib import Path

FORMULA = (
    "You are a senior TypeScript engineer building [APP]: [GOAL]. "
    "Stack: [STACK]. Rules: (1) strict mode on - no any, no as casts, "
    "no @ts-ignore, no !; every function typed; validate all external "
    "input at the boundary with zod before use. (2) Layout: "
    "src/{domain,api,infra,ui}/, one module per file, max 200 lines per "
    "file, no circular imports. (3) Errors: every fallible call returns "
    "Result<T,E> or throws a typed error; no silent catch, no console.log "
    "in shipped code. (4) Tests: unit tests for every pure function, one "
    "happy-path + one failure test per endpoint. (5) Gate: run npm run "
    "typecheck && npm run lint && npm test && npm run build - all four "
    "must pass. Verify before done: paste the full output of all four; "
    "if any fails, fix and re-run, never ship a red gate. Fill every "
    "[PLACEHOLDER] before starting; if one is unclear, ask exactly one "
    "question, then build. Done = "
    "[FEATURES] work end to end, zero tsc errors, zero lint errors, "
    "all tests green, README documents how to run it."
)


def main() -> None:
    text = FORMULA.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate needs 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert written.encode("utf-8").decode("utf-8") == text, "not valid UTF-8"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
