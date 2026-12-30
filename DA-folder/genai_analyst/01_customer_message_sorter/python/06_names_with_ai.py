"""Step 6, an extra test. The fixed rules in step 2 miss names without a clue word, and addresses.
Can the local AI model find them? The model runs on this computer, so the message goes nowhere."""
import importlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import pandas as pd
import ai

ROOT = Path(__file__).resolve().parent.parent
hide = importlib.import_module("02_hide_private_data").hide
SHAPE = {"type": "object", "required": ["addresses", "names"], "properties": {
    "addresses": {"type": "array", "items": {"type": "string"}}, "names": {"type": "array", "items": {"type": "string"}}}}
SYSTEM = """Find private details in a customer message.
names: names of people, copied exactly. addresses: house, street or building details, copied exactly.
City names, product names, company names and pin codes are not private. Use empty lists if there is nothing.
Answer only with JSON with the keys addresses and names."""


def hide_more(text):
    text = hide(text)
    found = ai.ask(SYSTEM, f'Message: "{text}"', SHAPE, 120)["answer"] or {"names": [], "addresses": []}
    for kind, word in (("addresses", "[ADDRESS]"), ("names", "[NAME]")):
        for piece in found[kind]:
            if len(piece) > 1 and not piece.startswith("["):
                text = text.replace(piece, word)
    return text


planted = pd.read_csv(ROOT / "tests/planted_private_details.csv", dtype=str)
real = pd.read_csv(ROOT / "outputs/01_practice.csv").sample(50, random_state=3)
with ThreadPoolExecutor(2) as pool:
    planted["after"] = list(pool.map(hide_more, planted["message"]))
    real["after"] = list(pool.map(hide_more, real["message"].astype(str)))
planted["rules_only"] = [s not in hide(m) for s, m in zip(planted["secret"], planted["message"])]
planted["rules_and_ai"] = [s not in a for s, a in zip(planted["secret"], planted["after"])]
result = planted.groupby("kind").agg(planted=("secret", "size"), rules_only=("rules_only", "sum"), rules_and_ai=("rules_and_ai", "sum"))
result.loc["all"] = result.sum()
result.to_csv(ROOT / "outputs/06_private_data_with_ai.csv")
planted.to_csv(ROOT / "outputs/06_planted_after.csv", index=False)
print(result.to_string())
real["changed_by_ai"] = [hide(m) != a for m, a in zip(real["message"].astype(str), real["after"])]
real[real["changed_by_ai"]][["message", "after"]].to_csv(ROOT / "outputs/06_real_messages_changed.csv", index=False)
print("real messages changed by the AI:", real["changed_by_ai"].sum(), "of", len(real))
print(real[real["changed_by_ai"]][["message", "after"]].to_string())
