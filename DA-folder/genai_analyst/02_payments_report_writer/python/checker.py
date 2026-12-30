"""Step 3. Checks every sentence of the AI against the facts it was given. No AI here, only fixed rules."""
import re

UP = ["up", "rose", "risen", "rising", "increase", "increased", "increasing", "grew", "grown", "growing", "growth", "higher", "climbed", "jumped", "gained", "rise"]
DOWN = ["down", "fell", "fallen", "falling", "decrease", "decreased", "decreasing", "decline", "declined", "declining", "dropped", "drop", "lower", "slipped", "shrank", "reduced"]
VERB = re.compile(r"\b(made|make|were|was|is|are|had|has|have|fell|rose|grew|received|recorded|reached|went|dropped|increased|decreased|declined|stood|saw|"
                  r"accounted|represented|totalled|totaled|led|climbed|remained|came|took|comprised|constituted|showed|processed|amounted)\b", re.I)
NUMBER = re.compile(r"₹?\s?(?:\d[\d,]*\d|\d)(?:\.\d+)?\s?(?:lakh crore|crore|lakh|%)?")


def _clean(text):
    return re.sub(r"\s+", " ", text.replace("Rs.", "₹").replace("Rs ", "₹").replace("₹ ", "₹").replace(" %", "%").replace(" percent", "%")).strip()


def _numbers(text):
    return [re.sub(r"\s+", " ", n).strip() for n in NUMBER.findall(text)]


def _directions(text):
    """Every direction word with its place in the text."""
    found = []
    text = re.sub(r"\b(made|make|makes|making) up\b", lambda m: "x" * len(m.group()), text, flags=re.IGNORECASE)   # "made up 64%" is not a rise
    for words, meaning in ((UP, "up"), (DOWN, "down")):
        for match in re.finditer(r"\b(" + "|".join(words) + r")\b", text.lower()):
            found.append((match.start(), meaning))
    return sorted(found)


def check(sentence, group):
    """Returns a list of problems. An empty list means that the sentence passed."""
    text, problems = _clean(sentence or ""), []
    if not text:
        return ["the sentence is empty"]

    # 1. Every number in the sentence has to be one of the given facts, with the same unit.
    allowed = {n for fact in group["facts"].values() for n in _numbers(str(fact))}
    for number in _numbers(text):
        if number not in allowed:
            problems.append(f"the number {number} is not in the facts")

    # 2. Nothing important may be missing.
    problems += [f"{needed} is missing" for needed in group["must"] if needed not in text]

    # 3. Up must not become down.
    directions = _directions(text)
    for number, truth in group.get("moves", []):
        if truth == "flat":
            continue
        if number is None:
            said = {meaning for _, meaning in directions}
        else:
            spot = text.find(number)
            said = {min(directions, key=lambda d: abs(d[0] - spot))[1]} if directions and spot >= 0 else set()
        if said and said != {truth}:
            problems.append(f"the direction is wrong or mixed: it should say {truth}" + (f" for {number}" if number else ""))
        if not said and number is None:
            problems.append(f"the sentence does not say that it went {truth}")

    # 4. A number must stand with the right place: the last place named before it, or the next one if none is named before.
    places = {place for _, place in group.get("belongs", [])}
    for number, place in group.get("belongs", []):
        spot = text.find(number)
        before = [(text.rfind(p, 0, spot), p) for p in places if text.rfind(p, 0, spot) >= 0]
        after = [(-text.find(p, spot), p) for p in places if text.find(p, spot) >= 0]
        if spot >= 0 and (before or after) and max(before or after)[1] != place:
            problems.append(f"{number} belongs to {place}")

    # 5. A change must stand with the right period: "4.4% from the quarter before", not "4.4% from a year ago".
    for number, period in group.get("compared_with", []):
        spot = text.find(number)
        if spot >= 0:
            rest = re.split(NUMBER, text[spot + len(number):])[0]
            if period not in rest:
                problems.append(f"it should say that {number} is against the {period} before")

    # 6. The number of a year ago must be told as the old one.
    if group.get("old"):
        spot = text.find(group["old"])
        rest = text[spot + len(group["old"]):]
        if spot >= 0 and not re.search(r"\bfrom $", text[:spot]) and not re.match(r"\s?(a year ago|last year|a year earlier|a year before)", rest):
            problems.append(f"it should say that {group['old']} was the number a year ago")

    # 7. It has to be a whole sentence.
    if not VERB.search(text) or not text.endswith(".") or not (text[0].isupper() or text[0] in "₹0123456789"):
        problems.append("it is not a full sentence with a verb and a full stop")
    return problems
