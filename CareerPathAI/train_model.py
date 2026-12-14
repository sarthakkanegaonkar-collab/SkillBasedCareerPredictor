"""Train a Random Forest on SYNTHETIC profiles and export it to model.json."""
import json
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from careers import CAREERS

rng = np.random.default_rng(42)
X, y = [], []
for name, target in CAREERS.items():
    noisy = np.clip(np.rint(rng.normal(target, 1.8, (600, len(target)))), 1, 10)
    X.extend(noisy.tolist())
    y.extend([name] * 600)

Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
model = RandomForestClassifier(n_estimators=40, max_depth=7, random_state=42).fit(Xtr, ytr)
print("Scores on synthetic data only (not real-world accuracy):")
print(classification_report(yte, model.predict(Xte)))

trees = []
for est in model.estimators_:
    t = est.tree_
    values = t.value[:, 0, :]
    probs = values / values.sum(axis=1, keepdims=True)
    trees.append([t.children_left.tolist(), t.children_right.tolist(), t.feature.tolist(),
                  t.threshold.tolist(), probs.round(4).tolist()])

with open("model.json", "w") as f:
    json.dump({"classes": model.classes_.tolist(), "trees": trees}, f)
