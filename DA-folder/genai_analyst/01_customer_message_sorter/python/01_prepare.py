"""Step 1. Read the messages, give the topics readable names, and split the test messages into two parts."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
topics = pd.read_csv(ROOT / "data/topics.csv")
names = topics.set_index("code")["topic"]


def read(file):
    data = pd.read_csv(ROOT / "data/raw" / file)
    data["message"] = data["sentence"].astype(str).str.strip()
    data["human_topic"] = data["label"].map(names)
    assert data["human_topic"].notna().all(), "a label has no name in topics.csv"
    return data[["message", "human_topic"]]


# 328 messages that people already sorted. The simple model learns from them, and the examples in the AI prompt come from them.
labelled = read("sofmattress_train.csv").drop_duplicates()
labelled.insert(0, "id", [f"L{i:03d}" for i in range(1, len(labelled) + 1)])

# 397 other messages. 100 are for practice: trying out prompts. The rest stays locked until the end.
test = read("sofmattress_test.csv")
test.insert(0, "id", [f"T{i:03d}" for i in range(1, len(test) + 1)])
practice = test.sample(100, random_state=7).sort_values("id")
final = test.drop(practice.index)

(ROOT / "outputs").mkdir(exist_ok=True)
labelled.to_csv(ROOT / "outputs/01_labelled.csv", index=False)
practice.to_csv(ROOT / "outputs/01_practice.csv", index=False)
final.to_csv(ROOT / "outputs/01_final.csv", index=False)
print(f"labelled {len(labelled)}, practice {len(practice)}, final {len(final)}")
print(f"'None of these' in final: {(final.human_topic == 'None of these').mean():.0%}")
