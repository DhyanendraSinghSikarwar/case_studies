"""Step 3. Let the AI model sort the messages.
practice: all three prompts on 100 messages, to choose one.   final: only the chosen prompt, once, on the 297 locked messages."""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
import ai
import prompts

ROOT = Path(__file__).resolve().parent.parent


def sort_messages(part, version):
    data = pd.read_csv(ROOT / f"outputs/02_{part}_safe.csv")
    system = prompts.build(version)
    with ThreadPoolExecutor(2) as pool:
        replies = list(pool.map(lambda m: ai.ask(system, f'Message: "{m}"', prompts.ANSWER_SHAPE, 60), data["safe_message"]))
    data["ai_topic"] = [r["answer"]["topic"] if r["answer"] else "NO ANSWER" for r in replies]
    data["ai_unsure"] = [r["answer"]["unsure"] if r["answer"] else True for r in replies]
    data["seconds"] = [r["seconds"] for r in replies]
    data["tokens_in"] = [r["tokens_in"] for r in replies]
    data["tokens_out"] = [r["tokens_out"] for r in replies]
    data.to_csv(ROOT / f"outputs/03_{part}_prompt{version}.csv", index=False)
    print(f"{part}, prompt {version}: same topic as the people in {(data.ai_topic == data.human_topic).mean():.1%} of {len(data)} messages", flush=True)


if __name__ == "__main__":
    part = sys.argv[1]
    for version in [int(v) for v in sys.argv[2:]] or [1, 2, 3]:
        sort_messages(part, version)
