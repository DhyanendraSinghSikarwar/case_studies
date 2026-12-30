# Can an AI answer from the handbook, and say "I don't know"?

**Want every detail?** [FULL_PROJECT_EXPLAINED.md](FULL_PROJECT_EXPLAINED.md) explains the idea, the data, each step, each decision and each number.

A personal RAG project: an assistant that answers employees' questions from 20 pages of a real handbook and shows its source. Tools: Python, embeddings, a free local AI model.

## What I found

| 40 test questions | With the handbook | The same AI without it |
|---|---:|---:|
| Right (of 30 that the handbook answers) | **24** | 2 |
| Wrong (of 30) | 1 | 13 |
| No answer (of 30) | 5 | 15 |
| Rightly said "I don't know" (of 10 that it does not answer) | 8 | 8 |

- **The search matters most.** Search by meaning had the right piece among the first 4 for 29 of 30 questions. Search by words managed 22. Mixing both, which many articles recommend, gave 26.
- **A proof is not a guarantee.** 3 of the 27 answers that were shown are wrong, and each one had a real sentence from the handbook next to it. I found them by reading all the answers.
- **Hidden orders did not work.** In 12 tries with traps inside a page, the AI followed none.

## The data

- 20 pages of the TTS Handbook of the US General Services Administration, public domain (CC0). About 22,000 words on leave, travel, equipment and work schedules.
- 52 questions that I wrote in the words of an employee, 12 for practice and 40 for the test. 13 of them have no answer in the handbook.

## How it works

| Step | File | What it does |
|---|---|---|
| 1 | `python/pieces.py` | Cuts the pages into 242 pieces, one per heading |
| 2 | `python/search.py` | Search by words (BM25), by meaning (embeddings), or both |
| 3 | `python/03_test_search.py` | Tests the search alone |
| 4 | `python/04_answer.py` | The AI copies the proof, then answers. A program checks the proof and the numbers |
| 5 | `python/05_score.py` | Marks the answers with and without the handbook |
| 6 | `python/06_trap_test.py` | Hides orders for the AI inside a page |
| | `docs/answers_read_by_hand.csv` | Every shown answer, read next to the handbook |

## Run it

1. `pip install -r requirements.txt`
2. `python run_all.py` uses the saved AI answers. No model is needed.
3. For your own questions, install [Ollama](https://ollama.com) (free), then `ollama pull qwen3:4b-instruct` and `ollama pull nomic-embed-text`. Ask: `python python/04_answer.py "Can I get time off to vote?"`

## Limits

- A US government handbook. Its rules do not apply to an Indian company.
- 40 questions by one person are a small test. Real employees ask in stranger ways.
- A small free model. A larger one was not tested.
- Not good enough to talk to employees alone. HR should check the answers first.
