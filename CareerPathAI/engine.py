"""Pure-Python inference, so the phone does not need scikit-learn."""
import json
import os
from careers import CAREERS, ROADMAP, SKILLS

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.json")) as f:
    MODEL = json.load(f)


def predict(ratings):
    totals = [0.0] * len(MODEL["classes"])
    for left, right, feature, threshold, probs in MODEL["trees"]:
        node = 0
        while left[node] != -1:
            node = left[node] if ratings[feature[node]] <= threshold[node] else right[node]
        totals = [a + b for a, b in zip(totals, probs[node])]
    scores = [(c, 100 * s / len(MODEL["trees"])) for c, s in zip(MODEL["classes"], totals)]
    return sorted(scores, key=lambda item: -item[1])[:3]


def strengths(career, ratings):
    pairs = zip(SKILLS, ratings, CAREERS[career])
    return [s for s, have, need in sorted(pairs, key=lambda p: -p[1] * p[2])[:3]]


def gaps(career, ratings):
    found = [(s, int(have), need) for s, have, need in zip(SKILLS, ratings, CAREERS[career]) if need > have]
    return sorted(found, key=lambda g: g[1] - g[2])


def roadmap(career, ratings):
    lines = []
    for i, (skill, _, _) in enumerate(gaps(career, ratings)[:4]):
        week = i * 3 + 1
        for j, step in enumerate(ROADMAP[skill]):
            lines.append(f"Week {week + j}: {skill} - {step}")
    return lines or ["You meet every target. Build a larger project for this role."]
