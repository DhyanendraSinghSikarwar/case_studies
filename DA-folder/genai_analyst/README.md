# GenAI analyst projects

Three personal projects that use an AI language model the way an analyst does: give it a clear task, put its answers into a fixed form, and check them against real numbers. They are not paid work or work for a company.

Each folder has a README with the question, the findings, the steps to run it and the limits, and a FULL_PROJECT_EXPLAINED.md that goes through every step, decision and number.

| Project | Question | Tools |
|---|---|---|
| [Customer message sorter](01_customer_message_sorter) | Can an AI sort a shop's chat messages by topic, and how far can it be trusted? | Python, prompts, scikit-learn, Excel |
| [Payments report writer](02_payments_report_writer) | Can an AI write 36 state reports every quarter without one wrong number? | SQL (DuckDB), Python, prompts, Excel |
| [Handbook question assistant](03_handbook_question_assistant) | Can an AI answer from a handbook, show its source, and say "I don't know"? | Python, embeddings, RAG, prompts |

**Where to start:** project 1. It is the easiest to explain, and the other two use the same way of calling the model.

## Which skill is where

| Skill that job ads ask for | Project |
|---|---|
| Clear prompts with a fixed answer format | 1, 2, 3 |
| Comparing prompt versions with numbers | 1 |
| Checking AI answers against the truth | 1 (people's choices), 2 (every number), 3 (the copied sentence) |
| Calling a model from Python, with speed and tokens recorded | 1, 2, 3 |
| Automating a report | 2 |
| Questions on data in plain English | 2 |
| RAG: search, pieces, embeddings, sources | 3 |
| Private data | 1 |
| Hidden instructions in documents (prompt injection) | 3 |
| SQL with window functions | 2 |

**Not covered:** Copilot in Power BI, because it needs a paid Fabric or Premium capacity, and agent libraries such as LangChain or LangGraph, which some ads for engineers ask for.

## The model

All three use **Qwen3 4B Instruct** through **Ollama**. It is free, needs no account, and runs on a normal laptop. The answers in the results are real answers of this model. They are saved in each project, so everything can be run and read without installing it. The number search in project 3 uses nomic-embed-text.

The code was run on Linux. It has not been run on Windows yet, and the Excel files have not been opened in Microsoft Excel yet.

## Data credits

- **Customer messages:** HINT3 by Haptik (Arora, Jain, Chaturvedi and Modi, 2020), Open Database License 1.0. Phone numbers and email addresses were replaced with placeholders. The changed files in `01_customer_message_sorter/data/raw` stay under the same licence.
- **Payments:** PhonePe Pulse, Community Data License Agreement Permissive 2.0.
- **Handbook:** TTS Handbook, US General Services Administration, public domain (CC0 1.0).
- **Models:** Qwen3 by Alibaba Cloud and nomic-embed-text by Nomic AI, both Apache 2.0. The models themselves are not in this folder.
