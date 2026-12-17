"""Lavender-forward Libre-inspired perfume, one 30 gram bottle.

Lavender leads both top and heart; 21 days of maceration rounds it out.
"""
import os

LINES = [
    "An original Libre-inspired perfume for one 30.0g bottle (not the proprietary formula):",
    "Top notes: 1.2g lavender, 0.7g mandarin, 0.3g blackcurrant, 0.5g petitgrain.",
    "Heart notes: 0.9g lavender, 0.6g orange blossom, 0.5g jasmine.",
    "Base notes: 0.6g musk, 0.4g vanilla, 0.2g cedar, 0.1g ambergris.",
    "Carrier: 24.0g perfumer's alcohol.",
    "Weigh the base into a clean glass bottle, stir in the heart, then the top, and add the alcohol last. Seal, shake gently for 1 minute, and macerate 21 days away from light, shaking twice a week. Rest 2 days, then decant or spray. Lavender leads, white flowers soften the middle, and vanilla-musk warms the dry-down. Patch test: apply a little inside one elbow and wait 24 hours; skip it if irritation appears.",
]


def render() -> str:
    return "\n".join(LINES)


if __name__ == "__main__":
    text = render()
    assert 1 <= len(text) + 1 <= 800, "outside gate 1-800"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
