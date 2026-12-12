from collections import Counter, defaultdict

LABELS = {"D": "Dragon", "T": "Tiger", "X": "Tie"}

def summarize(history):
    if not history:
        return "No results yet. Add outcomes with /add D, /add T, or /add X."
    counts = Counter(history)
    total = len(history)
    lines = [
        f"Recorded rounds: {total}",
        "Observed frequencies (descriptive only):",
    ]
    for code in ("D", "T", "X"):
        pct = counts[code] / total * 100
        lines.append(f"{LABELS[code]}: {counts[code]} ({pct:.1f}%)")

    transitions = defaultdict(Counter)
    for a, b in zip(history, history[1:]):
        transitions[a][b] += 1

    lines.append("\nObserved next-result counts by previous result:")
    for prev in ("D", "T", "X"):
        if transitions[prev]:
            detail = ", ".join(
                f"{LABELS[k]} {v}" for k, v in transitions[prev].most_common()
            )
            lines.append(f"After {LABELS[prev]}: {detail}")
    lines.append(
        "\nThis is historical description, not a reliable prediction. "
        "Each round may be independent; no outcome is guaranteed."
    )
    return "\n".join(lines)
