"""The three prompts. Each one adds one thing to the one before, so the gain of each part can be measured."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TOPICS = pd.read_csv(ROOT / "data/topics.csv")
NAMES = TOPICS["topic"].tolist()

# The fixed answer format. The model cannot write a topic that is not in the list.
ANSWER_SHAPE = {
    "type": "object",
    "properties": {"topic": {"type": "string", "enum": NAMES}, "unsure": {"type": "boolean"}},
    "required": ["topic", "unsure"],
}

ROLE = "You sort customer messages for an online mattress shop in India. Choose the one topic that fits best."
FORMAT = ('Answer only with JSON in this shape: {"topic": "<one topic from the list>", "unsure": <true or false>}. '
          "Set unsure to true if a second topic fits almost as well, or if the message is not clear.")


def _examples(per_topic=3):
    """The shortest different examples of each topic, from messages that people already sorted."""
    labelled = pd.read_csv(ROOT / "outputs/02_labelled_safe.csv")
    labelled["length"] = labelled["safe_message"].str.len()
    lines = []
    for topic, group in labelled.sort_values(["length", "id"]).groupby("human_topic", sort=False):
        middle = group.iloc[len(group) // 2 - per_topic // 2:][:per_topic]      # around the usual length
        lines += [f'"{m}" -> {topic}' for m in middle["safe_message"]]
    return lines


def build(version):
    if version == 1:          # only the names of the topics
        body = ["Topics:"] + [f"- {t}" for t in NAMES]
    else:                     # names and their meaning
        body = ["Topics and what they mean:"] + [f"- {r.topic}: {r.meaning}" for r in TOPICS.itertuples()]
        body += ["Rules:",
                 "- Messages can be short, misspelled, or in Hindi written with English letters.",
                 "- Choose None of these when the customer does not clearly ask about one of the other topics. Do not guess."]
    if version == 3:          # and examples
        body += ["Examples:"] + _examples()
    return "\n".join([ROLE, *body, FORMAT])


if __name__ == "__main__":
    for version in (1, 2, 3):
        (ROOT / f"docs/prompt_{version}.txt").write_text(build(version), encoding="utf-8")
        print(version, len(build(version).split()), "words")
