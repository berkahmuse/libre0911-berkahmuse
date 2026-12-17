import os

PARTS = ['An', 'original', 'Libre-inspired', 'perfume', 'for', 'one', '30.0g', 'bottle', '(not', 'the', 'proprietary', 'formula):\nTop', 'notes:', '1.2g', 'lavender,', '0.7g', 'mandarin,', '0.3g', 'blackcurrant,', '0.5g', 'petitgrain.\nHeart', 'notes:', '0.9g', 'lavender,', '0.6g', 'orange', 'blossom,', '0.5g', 'jasmine.\nBase', 'notes:', '0.6g', 'musk,', '0.4g', 'vanilla,', '0.2g', 'cedar,', '0.1g', 'ambergris.\nCarrier:', '24.0g', "perfumer's", 'alcohol.\nWeigh', 'the', 'base', 'into', 'a', 'clean', 'glass', 'bottle,', 'stir', 'in', 'the', 'heart,', 'then', 'the', 'top,', 'and', 'add', 'the', 'alcohol', 'last.', 'Seal,', 'shake', 'gently', 'for', '1', 'minute,', 'and', 'macerate', '21', 'days', 'away', 'from', 'light,', 'shaking', 'twice', 'a', 'week.', 'Rest', '2', 'days,', 'then', 'decant', 'or', 'spray.', 'Lavender', 'leads,', 'white', 'flowers', 'soften', 'the', 'middle,', 'and', 'vanilla-musk', 'warms', 'the', 'dry-down.', 'Patch', 'test:', 'apply', 'a', 'little', 'inside', 'one', 'elbow', 'and', 'wait', '24', 'hours;', 'skip', 'it', 'if', 'irritation', 'appears.']


def render() -> str:
    return " ".join(PARTS)


if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")
