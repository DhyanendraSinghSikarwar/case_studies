# Customer message sorter: the full project explained

This file explains the whole project from the first question to the last test. The README is the short version. This is the long one.

**How to read it:** parts 1 to 5 give the idea. Then open the Python files beside parts 7 to 12. Parts 15 and 16 are for revision.

## Contents

1. [The project in one minute](#1-the-project-in-one-minute)
2. [What has been run and what has not](#2-what-has-been-run-and-what-has-not)
3. [How the problem was approached](#3-how-the-problem-was-approached)
4. [Words to know](#4-words-to-know)
5. [How the AI model works here](#5-how-the-ai-model-works-here)
6. [The data](#6-the-data)
7. [Step 1: prepare and split](#7-step-1-prepare-and-split)
8. [Step 2: hide private details](#8-step-2-hide-private-details)
9. [Step 3: the three prompts](#9-step-3-the-three-prompts)
10. [Calling the model from Python](#10-calling-the-model-from-python)
11. [Step 4: compare with people and with simpler methods](#11-step-4-compare-with-people-and-with-simpler-methods)
12. [Results](#12-results)
13. [Mistakes made on the way](#13-mistakes-made-on-the-way)
14. [What the shop should do, and the limits](#14-what-the-shop-should-do-and-the-limits)
15. [Questions people ask about this project](#15-questions-people-ask-about-this-project)
16. [Numbers to remember](#16-numbers-to-remember)
17. [Run it with your own model](#17-run-it-with-your-own-model)

---

## 1. The project in one minute

**The question:** An online shop gets hundreds of chat messages. Can an AI model read each one and say what it is about, well enough to be useful? And how do we know?

**Why a business cares:** If the topics are known, each message goes to the right team, and the manager sees what customers ask about most. Reading by hand is slow.

**The data:** 725 real and training messages from the chat of an Indian mattress shop, already sorted by people into 21 topics. Because people have sorted them, the AI can be marked like an exam.

**The answer,** from 297 messages that were kept locked until the end:

- The AI chose the same topic as the people in **72%** of the messages. The people who made the data agreed with each other in about 76%.
- A small machine learning model got **70%** and a list of key words **68%**. The gap to the AI is too small to be sure of.
- The AI says "I am unsure" at the wrong moments, so that sign is useless.
- **But when the AI and the small model agree, they are right in 92%.** That is 59% of the messages. These can be sorted without a person. The other 41% go to a person.

**The flow of the whole project:**

```
messages (CSV)
   |  01_prepare.py              100 for practice, 297 locked for the final test
   |  02_hide_private_data.py    phone numbers, emails, names are replaced
   v
safe messages
   |  prompts.py                 three versions of the instructions
   |  03_sort_with_ai.py         the AI model gives each message one topic
   v
AI topics  ->  04_compare.py     against people, key words and a small model
           ->  05_excel_report.py   report for the manager, list for a person to check
```

## 2. What has been run and what has not

Never claim something that has not been done.

| Part | State |
|---|---|
| All Python steps | Run. A second run from a clean copy gave the same results |
| The AI answers | Real answers of the model Qwen3 4B, run on a computer with Ollama. Every answer is saved in `saved_answers.jsonl` |
| The 12 tests in `tests/` | Run. All pass |
| The Excel report | Made by Python. The formulas were calculated in LibreOffice and compared with Python. **Not opened in Microsoft Excel yet** |
| Running on Windows | **Not done yet.** The code was run on Linux. It uses only normal Python, so it should work, but check it |
| Use in a real shop | No. This is a personal project on public data |

## 3. How the problem was approached

1. **Start with the exam, not with the AI.** Before any prompt was written, 297 messages were put away. They were used once, at the end.
2. **Hide private details first.** Nothing goes to a model before phone numbers, emails and names are replaced.
3. **Build the prompt in steps.** Version 1 has only the topic names. Version 2 adds their meaning. Version 3 adds examples. So the gain of each part can be measured.
4. **Force a fixed answer format.** The model must choose from a list. Free text cannot be counted.
5. **Always compare with something simple.** Two methods without AI do the same exam. If they win, the AI is not needed.
6. **Look at the mistakes one by one.** The average hides the reason.
7. **Decide what a person must still check.**

### Main choices, and what was not done

| Choice | Why | What was not done, and why |
|---|---|---|
| A small model on the own computer | Free, and the messages never leave the computer | A paid service such as ChatGPT or Claude would probably be more accurate, but costs money and sends data out |
| One topic per message | The people also gave one topic | Several topics per message. Some messages do ask two things |
| Temperature 0 | The same message gives the same answer | A higher temperature gives more variety. Useful for writing, bad for sorting |
| Compare with people's topics | The only way to measure | Asking the AI if it was right. See part 12 for why that is weak |
| No training of the AI model | Not needed to learn the main lesson | Fine-tuning needs more labelled messages and a strong graphics card |

## 4. Words to know

| Word | Meaning |
|---|---|
| Large language model (LLM) | A program that has read a huge amount of text and continues a text word by word |
| Prompt | The instructions and the question that are sent to the model |
| System prompt | The fixed part with the rules. The user part is the message itself |
| Zero-shot / few-shot | A prompt without examples / with a few examples |
| Token | A piece of a word. English has about 1.3 tokens per word. Price and speed are counted in tokens |
| Temperature | How much the model may vary. 0 means it always takes the most likely next piece |
| Structured output, JSON schema | A fixed form for the answer, so that a program can read it |
| Hallucination | The model says something that is not true, in a confident tone |
| Label | The right topic, given by a person |
| Accuracy | Share of messages with the right topic |
| Recall ("found") | Of all real "Price" messages, how many did the AI find? |
| Precision ("trusted") | Of all messages that the AI calls "Price", how many really are? |
| Baseline | A simple method to compare with |
| Out of scope | A message that fits none of the topics |
| Data leak | Something from the exam slips into the preparation, and the result looks better than it is |

## 5. How the AI model works here

The model is **Qwen3 4B Instruct** (version 2507). It has 4 billion numbers inside, which were set while it was reading text. It is open (Apache 2.0 licence) and free. It is stored with 4 bits per number ("Q4_K_M"), so it needs only 2.5 GB. That is called quantization: a little less exact, much smaller.

**What happens with one message:**

1. The program sends two texts: the rules (system prompt) and `Message: "Is COD option available"`.
2. The model cuts them into tokens and works out, for every token it knows, how likely it is to come next.
3. The fixed form limits the choice. After `{"topic": "` only the start of one of the 22 topic names is allowed.
4. With temperature 0 it takes the most likely one, again and again, until the form is complete.

**What it does not do:** it does not look anything up, it does not remember the last message, and it does not know whether it is right.

## 6. The data

**Source:** HINT3, published by the Indian company Haptik with a research paper (Arora and others, 2020). Licence: Open Database License (ODbL) 1.0. The file used is version 2 of the set called SOFMattress.

| File | Rows | What it is |
|---|---:|---|
| `sofmattress_train.csv` | 328 (324 different ones) | Examples written by experts who tried to write like customers |
| `sofmattress_test.csv` | 397 | First messages of real customers in a live chat, collected over 15 days |

**One row is one message** with two columns: `sentence` and `label`.

**Three things to know about it:**

- **The real messages are messy.** "Wats the cost for mattress", "8 inch chaiye mujhr", "72*72inch what size in foot".
- **More than a third fits no topic** (36% of the locked part). Greetings, a single number, "Hy", complaints about the website. In the original file this is called `NO_NODES_DETECTED`. Here it is "None of these".
- **People also disagree.** The paper reports 75.8% agreement between the people who sorted the shop's messages. So nobody should expect 100% from an AI. The paper also says that messages in mixed languages were put under "None of these", even when a person can understand them.

**One change was made:** the authors had already replaced phone numbers with one number and email addresses with one address. These were replaced again with clear placeholders (`9000000000`, `name@example.com`). The changed files stay under the same licence, ODbL.

`data/topics.csv` holds a readable name, a team and a one-line meaning for each topic. The names, teams and meanings were written for this project.

## 7. Step 1: prepare and split

**File:** `python/01_prepare.py`

1. Read both files and replace the technical labels with readable names. The line `assert data["human_topic"].notna().all()` stops the program if a label has no name.
2. Remove 4 double rows from the labelled examples.
3. Take 100 of the 397 real messages for practice, at random. `random_state=7` makes the choice the same on every run.
4. The other 297 are the final test.

**Why split?** If a prompt is changed until it does well on some messages, it does well on **those** messages. Only new messages show how good it really is.

**Why is the training file not used for practice?** It has no "None of these" at all, and real customers write differently.

## 8. Step 2: hide private details

**File:** `python/02_hide_private_data.py`

The model in this project runs on the own computer. Most companies use a paid service, and then every message leaves the company. So private details are replaced **before** the call.

**Fixed rules (regular expressions):**

| Rule | Finds | Example |
|---|---|---|
| EMAIL | text, @, text, dot, text | `ravi.k@example.com` |
| UPI_ID | text, @, a word without a dot | `ravi.k@okbank` |
| CARD | 16 digits, with or without spaces | `4000 1234 5678 9010` |
| ID_NUMBER | 12 digits, like an Aadhaar number | `2000 1234 5678` |
| PHONE | 10 digits that start with 6 to 9, with or without +91 or 0 | `+91 9000000003` |
| NAME | the word after "my name is", "name:", "myself" | `My name is Ravi Kumar` |

**The order matters.** An email address starts like a UPI ID, so the email rule runs first. A card number contains 12 digits, so the card rule runs before the ID rule.

**Reading the phone rule:** `(?<!\d)(?:\+?91[ -]?|0)?[6-9]\d{4}[ -]?\d{5}(?!\d)`

- `(?<!\d)` no digit just before, so the rule does not cut a piece out of a longer number
- `(?:\+?91[ -]?|0)?` maybe +91, 91 or 0
- `[6-9]\d{4}[ -]?\d{5}` ten digits, the first one 6, 7, 8 or 9, maybe with a space in the middle
- `(?!\d)` no digit just after

**The test.** Real messages have few private details, so 52 messages with **made-up** details were written (`tests/planted_private_details.csv`). The secret is known, so misses can be counted:

| Kind | Planted | Hidden by the rules | Missed |
|---|---:|---:|---:|
| Email | 10 | 10 | 0 |
| Card number | 4 | 4 | 0 |
| 12-digit ID | 3 | 3 | 0 |
| UPI ID | 5 | 5 | 0 |
| Phone | 12 | 10 | 2 |
| Name after a clue word | 8 | 8 | 0 |
| Name without a clue word | 6 | 0 | 6 |
| Address | 4 | 0 | 4 |

The two missed phones are written in an unusual way: `9000 000 011` and `900.000.0012`. Names such as "This is Kiran, my bed is late" cannot be found with a simple rule. **So the honest answer to "is it safe?" is: safer, not safe.**

**An extra test** (`python/06_names_with_ai.py`) lets the local AI model look for names and addresses after the rules. The result:

| | Rules only | Rules and AI |
|---|---:|---:|
| Names without a clue word (6) | 0 | **6** |
| Addresses (4) | 0 | **4** |
| All 52 made-up details | 40 | **50** |

Only the two phones in the unusual format are still missed. The price: in 2 of 50 real messages the AI also replaced a place name ("494001 jagdalpur chhattisgarh"), and then the delivery question loses its town. **This only makes sense with a model on the own computer.** Sending a message to an outside service to find out whether it holds private details would defeat the purpose. The sorting in step 3 uses the rules only.

In the real messages the rules changed 10 of 397. They left pin codes, sizes and prices alone, which matters, because these are needed to understand the message. The tests in `tests/test_hide.py` check both sides.

## 9. Step 3: the three prompts

**File:** `python/prompts.py`. The finished prompts are in `docs/prompt_1.txt` to `prompt_3.txt`. Read them.

| Version | What is in it | Words | Right on the 100 practice messages |
|---|---|---:|---:|
| 1 | The task and the 22 topic names | 132 | 66% |
| 2 | Version 1, one line of meaning per topic, and two rules | 399 | **78%** |
| 3 | Version 2, and three examples per topic | 899 | **78%** |

Only version 2 was used on the locked messages.

**What the meanings changed.** Version 1 never knew what "None of these" was for. It put a lonely phone number under "Wants to buy or a call". Version 2 explains: *only a number or a place name; a greeting; not clear; a problem with the website; lockdown questions*. These cases were taken from the practice messages.

**Why version 2 was chosen.** Version 3 was not better, only longer. It fixed the "difference between ergo and ortho" messages and broke others. Longer prompts cost more tokens and time: about 1,226 tokens per message instead of 528. With equal results, take the shorter one.

**The parts of a good prompt, seen in version 2:**

1. **Role and task:** "You sort customer messages for an online mattress shop in India. Choose the one topic that fits best."
2. **The choices, with their meaning.**
3. **Rules for the hard cases:** "Choose None of these when the customer does not clearly ask about one of the other topics. Do not guess."
4. **The answer format,** at the end: `{"topic": "<one topic from the list>", "unsure": <true or false>}`

**The fixed form.** The same form is also given to Ollama as a JSON schema:

```python
ANSWER_SHAPE = {
    "type": "object",
    "properties": {"topic": {"type": "string", "enum": NAMES}, "unsure": {"type": "boolean"}},
    "required": ["topic", "unsure"],
}
```

`enum` is the important word. The model **cannot** write "Pricing question" or "price/cost". It must take one of the 22 names. Without this, an analyst spends the day cleaning up spellings.

## 10. Calling the model from Python

**File:** `python/ai.py`, about 60 lines. The heart of it:

```python
body = {
    "model": MODEL, "stream": False, "format": schema,
    "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    "options": {"temperature": 0, "seed": 1, "num_predict": max_tokens, "num_ctx": 4096},
}
```

- `format` is the fixed form. `num_predict` is the longest answer allowed, so that a broken answer cannot run forever. `num_ctx` is the room for prompt and answer together.
- The answer comes back as text and is read with `json.loads`. If that fails, the message counts as "NO ANSWER". It is never guessed.

**Saved answers.** The program makes a fingerprint (a hash) of the whole request. If an answer with this fingerprint is already in `saved_answers.jsonl`, it is used. This has three advantages: the project runs without a model, a second run is instant and free, and everyone can read what the model really said. If one word in the prompt changes, the fingerprint changes and the model is asked again.

**Two messages at a time.** `ThreadPoolExecutor(2)` sends two requests side by side, because the model server can work on two.

A paid service is called in almost the same way. The address, the key and the names of the fields change. The key must be kept in an environment variable and never in the code.

## 11. Step 4: compare with people and with simpler methods

**File:** `python/04_compare.py`

**Method A, key words.** 21 rules in a fixed order, for example `cancel` -> Cancel order, `\bemi\b|instal|financ` -> Pay in instalments. The first match wins. No match means "None of these". They were written from the labelled examples.

**Method B, a small model.** TF-IDF and logistic regression, trained on the 324 labelled examples.

- **TF-IDF** turns a message into numbers. A word counts more if it is frequent in the message and rare in the others. Here it is also done with pieces of 2 to 5 letters, so "delivry" is still close to "delivery".
- **Logistic regression** learns a weight for each word and topic, and gives a chance for each topic.
- The training examples hold no "None of these". So the model says it when its best guess is below a limit. The limit (0.35) was chosen on the practice messages.

**How the scores are made:**

```
found   (recall)    = messages where both say "Price" / messages where people say "Price"
trusted (precision) = messages where both say "Price" / messages where the AI says "Price"
```

**Worked out for "Delivery area":** people gave this topic to 16 messages, the AI to 26, and both to 15.

- Found: 15 / 16 = **94%**. The AI misses almost none.
- Trusted: 15 / 26 = **58%**. But it uses the topic too often, for example for "Available in Pakistan?" (the people said: Shops and dealers).

One number alone would hide this. An AI that answers "Delivery area" to everything finds 100% of them.

**How sure is the result?** With 297 messages, luck matters. The program draws 297 messages at random from the 297, with repeats, 4,000 times, and works out the score each time (bootstrap). The middle 95% of these scores is the range shown.

## 12. Results

All on the 297 locked messages.

### Which method wins?

| Method | Right | 95% range | Right when a topic exists (190) | Right when it is "None of these" (107) |
|---|---:|---:|---:|---:|
| Always "None of these" | 36.0% | | 0% | 100% |
| Key words | 68.0% | 62 to 73% | 71% | 63% |
| Small model, 324 labelled examples | 70.0% | 65 to 75% | 64% | **81%** |
| **AI, prompt 2** | **72.1%** | 67 to 77% | **77%** | 63% |

**The honest reading:** the AI is in front, but only by 2.0 points, and the 95% range of the gap goes from -4.7 to +8.4. Zero is inside. **Nobody can say from this test that the AI is better.**

**They are good at different things.** The AI understands real questions better (77% against 64%). The small model is better at saying "this is nothing" (81% against 63%). The AI wants to be helpful and finds a topic for everything.

**The practice score was too kind.** Prompt 2 had 78% on the practice messages and 72% on the new ones. That is normal: the prompt was written while looking at the practice messages. This is why the locked messages exist.

### Topic by topic

| Topic | Count by people | Count by AI | Found | Trusted |
|---|---:|---:|---:|---:|
| None of these | 107 | 75 | 63% | 89% |
| Price | 18 | 21 | 94% | 81% |
| Delivery area | 16 | 26 | 94% | 58% |
| Standard sizes | 15 | 16 | 80% | 75% |
| Late delivery | 14 | 9 | **36%** | 56% |
| Compare products | 14 | 9 | **36%** | 56% |
| Custom size | 14 | 18 | 100% | 78% |
| Wants to buy or a call | 14 | 21 | 100% | 67% |
| Shops and dealers | 10 | 5 | 40% | 80% |
| Cash on delivery | 9 | 10 | 100% | 90% |
| Return or exchange | 8 | 8 | 100% | 100% |
| Cancel order | 4 | 4 | 100% | 100% |

All topics are in `outputs/04_topics.csv`.

**The most common mix-ups:**

| People said | AI said | Messages | Why |
|---|---|---:|---|
| None of these | Delivery area | 6 | "Is it will come delivery in the lockdown period" |
| Compare products | Ergo mattress | 5 | "Difference between ergo and ortho". The AI jumps to the first product name |
| Compare products | Ortho mattress and back pain | 4 | The same question, other order |
| Shops and dealers | Delivery area | 5 | "Is it available in Lucknow?" can mean both |
| Late delivery | Order status | 5 | "Ordered on 18 march". A person sees that the customer has waited too long |

**Late delivery is the expensive one.** An angry customer whose bed has not come is sorted as a normal question. The AI finds only 5 of 14.

### Who should look at which message?

| Group | Messages | AI is right |
|---|---:|---:|
| AI says it is unsure | 47 | 87% |
| AI says it is sure | 250 | 69% |
| **AI and small model agree** | **175** | **92%** |
| AI and small model disagree | 122 | 43% |

**The AI's own doubt is worthless here.** It was right more often when it said "unsure". The reason is simple: all 47 of these messages are ones that it put under "None of these". It takes "the message is unclear" for "I am unsure".

**Two different methods that agree are a much better sign.** They make different mistakes, so they are rarely wrong together. This is the most useful result of the project.

**Speed and size:** about 3.5 seconds per message with two at a time on this computer, 528 tokens in, 15 tokens out.

## 13. Mistakes made on the way

**1. The model answered with nothing.** In the first try some answers were empty, after the full 200 tokens. The form allows spaces between its parts, and the model wrote only spaces until the limit. The reason: the prompt did not say that the answer must be JSON. After the line "Answer only with JSON in this shape" was added, it never happened again. **Lesson:** say the format in the prompt **and** set the fixed form.

**2. The order of the fields.** Ollama writes the fields in alphabetical order. A field called "sure" came before "topic", so the model said how sure it was before it had chosen a topic. The field is now called "unsure", which comes after "topic".

**3. The prompt and the people did not mean the same.** The prompt says that messages in Hindi are fine. The people put many of these under "None of these". Some "mistakes" of the AI are therefore sensible answers. The prompt was not changed after this was seen in the final messages.

## 14. What the shop should do, and the limits

**What to do with this**

1. **Sort automatically only when both methods agree.** That is 59% of the messages with 92% right.
2. **Send the rest to a person,** with the AI's topic as a suggestion.
3. **Add key words for late delivery.** A date, "days", "still", "not yet": such messages should always go to a person.
4. **Make "None of these" smaller.** A third of the messages has no topic. Many ask about delivery during the lockdown or have a problem with the website. These could be two new topics.
5. **Do not buy an expensive AI because of this test.** The simple methods are almost as good on this job. The AI pays off when topics change often, because a new topic needs one line of text and no labelled examples.

**Limits**

- **One shop, 397 real messages, collected before 2021.** Many are about the lockdown. Results for another shop will differ.
- **The labels are not perfect.** "500065" is "None of these", but "600041 is my pincode Chennai is delivery available" is "Delivery area". For short messages the choice is a matter of taste.
- **Small topics have few messages.** With 3 or 4 messages, one mistake changes the share by 25 points or more.
- **I had seen some of the test messages** while getting to know the file, before the split. The meanings and key words come from the practice and the labelled messages, but a completely blind test would be cleaner.
- **A small model.** A larger one would probably do better. That was not tested.

**What could come next:** let two people sort the messages again and compare them with each other, try a second model on the same exam, or let the AI give two topics when a message asks two things.

## 15. Questions people ask about this project

**Why use an AI model at all, if simple methods exist?** Compare them on the same exam, then decide. The table in part 12 is the answer. An AI needs no labelled examples and understands new wording. Key words are free, fast and easy to explain.

**How do you know the AI is right?** People had sorted the same messages. I counted how often both agree, on messages that were not used while writing the prompt.

**Why not 100%?** Three reasons: unclear messages, a small model, and people who also disagree. The authors of the data report 75.8% agreement between the people themselves.

**What is the difference between precision and recall?** Take "Price". Recall: of all real price questions, how many were found? Precision: of all messages called "Price", how many really are? If missing a message is expensive (a complaint), look at recall. If a wrong alarm is expensive, look at precision.

**What is few-shot prompting, and did it help?** Giving examples in the prompt. Here it did not help more than one line of meaning per topic, and it more than doubled the length.

**What is temperature, and why 0?** It sets how much the answer may vary. For sorting, the same message must always get the same topic.

**How do you make sure the answer can be used by a program?** With a fixed form (JSON schema) and a list of allowed values (enum). And I say it in the prompt too, because the form alone gave empty answers.

**Can you ask the AI how sure it is?** You can, but check it. The table "Who should look at which message" in part 12 shows how much that is worth here.

**How do you protect customers' private data?** Send only what is needed, replace private details first, and prefer a model on the own computer. Then test the hiding with made-up details, because rules miss things. Mine miss names without a clue word and addresses.

**What would it cost with a paid service?** Cost is tokens times price. Prompt 2 uses about 528 tokens in and 15 out per message, so 1,000 messages are about 528,000 tokens in and 15,000 out. Multiply by today's price of the service. Many services charge less for the part of the prompt that repeats.

**How would you use it every day?** Save each new message, run steps 2 and 3 every hour, send the doubtful ones to a person, and compare 50 random messages a month with a person's choice. If the share falls, look at the prompt again.

**What is the difference between this and training a model?** The small model in this project was trained on 324 examples. The AI model was not trained at all. It only got instructions.

**What was the hardest part?** "None of these". The AI wants to be helpful and finds a topic for everything.

**What would you do with more time?** Ask two people to sort the final messages again, and try a second model on the same exam.

## 16. Numbers to remember

| Number | What it is |
|---:|---|
| 324 / 100 / 297 | labelled examples / practice messages / final messages |
| 21 topics + 1 | "None of these" is the extra one |
| 66% / 78% / 78% | prompts 1, 2, 3 on the practice messages |
| 72.1% | AI on the final messages (range 67 to 77%) |
| 70.0% / 68.0% | small model / key words on the same messages |
| 75.8% | agreement between the people, from the paper |
| 92% of 175 | right when the AI and the small model agree |
| 43% of 122 | right when they disagree |
| 87% against 69% | right when the AI says "unsure" / "sure" |
| 5 of 14 | late deliveries that the AI found |
| 40 of 52 / 50 of 52 | made-up private details hidden by the rules / by the rules and the AI |

## 17. Run it with your own model

The project runs without a model, because the answers are saved. To ask the model again:

1. Install Ollama from ollama.com (free, no account). A laptop with 8 GB of memory is enough for this model. It uses the processor if there is no graphics card.
2. In a terminal: `ollama pull qwen3:4b-instruct` (about 2.5 GB).
3. Test it: `ollama run qwen3:4b-instruct "Say hello"`.
4. Run with fresh answers. In PowerShell: `$env:AI_FRESH="1"; python run_all.py`

On the computer used here (4 processor cores, no graphics card) one message took about 3.5 seconds, with two at a time. Small differences from the saved answers are normal on another computer.

**The model file used here** came from the Docker Hub copy of the same model (`ai/qwen3:4b-instruct-2507-q4_K_M`) and was loaded into Ollama under the name `qwen3:4b-instruct`.
