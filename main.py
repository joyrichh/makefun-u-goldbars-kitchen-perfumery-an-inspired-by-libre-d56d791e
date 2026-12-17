#!/usr/bin/env python3
"""Kitchen Perfumery: an original Libre-inspired recipe in exact grams.

Every ingredient for one 10g bottle is weighed in grams and the amounts
sum to exactly 10.00g, grouped top/heart/base so a beginner sees the
structure while weighing once at a kitchen table, no drop conversions.
"""
import os
from pathlib import Path

GATE_MAX_CHARS = 800
LINES = (
    "Libre-inspired kitchen perfume, one 10g bottle (original blend)",
    "Top: lavender oil 0.60g, mandarin oil 0.40g, blackcurrant bud "
    "absolute 0.10g, petitgrain oil 0.20g",
    "Heart: lavender carries through, orange blossom absolute 0.30g, "
    "jasmine absolute 0.20g",
    "Base: musk accord 0.40g, vanilla absolute 0.20g, cedarwood oil "
    "0.25g, ambergris accord 0.15g",
    "Perfumer's alcohol 7.20g (total exactly 10.00g)",
    "Mix: weigh base, heart, then top into a clean glass vial; swirl "
    "1 minute. Add alcohol, cap, shake gently.",
    "Macerate 14 days in a dark cupboard, shaking once daily; chill "
    "2 hours, coffee-filter into a spray bottle, rest 2 days.",
    "Safety: patch-test one spray on inner elbow, wait 24 hours; stop "
    "if red or itchy. Keep from eyes and flames.",
)
NOTES = ("lavender", "mandarin", "blackcurrant", "petitgrain",
         "orange blossom", "jasmine", "musk", "vanilla", "cedar",
         "ambergris")

def build_entry_text() -> str:
    return "\n".join(LINES) + "\n"

def check_gate(payload: str) -> None:
    assert payload.isascii()
    for note in NOTES:
        assert note in payload, note
    assert "patch-test" in payload and "Macerate" in payload
    grams = (0.60, 0.40, 0.10, 0.20, 0.30, 0.20,
             0.40, 0.20, 0.25, 0.15, 7.20)
    assert abs(sum(grams) - 10.00) < 1e-9, sum(grams)
    assert 1 <= len(payload) <= GATE_MAX_CHARS, len(payload)

def deliver() -> Path:
    payload = build_entry_text()
    check_gate(payload)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target

if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(build_entry_text())} chars, gate {GATE_MAX_CHARS})")
