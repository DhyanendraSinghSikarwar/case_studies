# Can an AI sort customer messages, and how far can it be trusted?

**Want every detail?** [FULL_PROJECT_EXPLAINED.md](FULL_PROJECT_EXPLAINED.md) explains the data, each step, each decision and each number.

A personal project on real chat messages to an Indian mattress shop. Tools: Python, prompts, a free local AI model, scikit-learn, Excel.

## What I found

Tested on 297 messages that were kept locked until the end:

| Method | Same topic as the people |
|---|---:|
| Always "None of these" | 36% |
| Key words | 68% |
| Small machine learning model, 324 labelled examples | 70% |
| **AI model, only instructions** | **72%** |

- **The AI is not clearly better.** The gap to the small model is 2 points, and it could be luck (95% range from -5 to +8).
- **The people who sorted this data agreed with each other in about 76%.** So 72% is closer to the limit than it looks.
- **Do not ask the AI how sure it is.** It was right in 87% when it said "unsure" and in 69% when it said "sure".
- **Ask two different methods.** Where the AI and the small model agree (59% of the messages), they are right in **92%**. Those can be sorted alone. The rest goes to a person.

## The data

HINT3 by Haptik, version 2, the SOFMattress part (Open Database License). 328 examples written by experts and 397 first messages of real customers, sorted by people into 21 topics.

## How it works

| Step | File | What it does |
|---|---|---|
| 1 | `python/01_prepare.py` | 100 messages for practice, 297 locked |
| 2 | `python/02_hide_private_data.py` | Replaces phone numbers, emails, cards, UPI IDs and names before the AI sees a message |
| 3 | `python/prompts.py`, `python/03_sort_with_ai.py` | Three versions of the prompt, tested on the practice messages. The answer has a fixed form |
| | `python/ai.py` | Calls the model and saves every answer |
| 4 | `python/04_compare.py` | AI against people, key words and the small model |
| 5 | `python/05_excel_report.py` | Report for the shop: `outputs/customer_topics_report.xlsx` |
| 6 | `python/06_names_with_ai.py` | Extra: the local AI finds names and addresses that the rules miss (50 of 52 made-up details hidden, 40 with the rules alone) |

**The gain from a better prompt,** on the practice messages: topic names only 66%, with one line of meaning per topic 78%, with examples as well 78%.

## Run it

1. `pip install -r requirements.txt`
2. `python run_all.py` uses the saved AI answers. No model is needed.
3. To ask the model again, install [Ollama](https://ollama.com) (free), run `ollama pull qwen3:4b-instruct`, and set `AI_FRESH=1`.

## Limits

- One shop, 297 test messages, many from the lockdown time.
- The labels are partly a matter of taste, and messages in mixed Hindi and English were often put under "None of these".
- A small free model. A larger one was not tested.
- Late deliveries are the weak point: the AI found 5 of 14.
