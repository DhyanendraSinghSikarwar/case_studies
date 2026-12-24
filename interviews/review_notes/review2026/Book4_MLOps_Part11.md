# Review 2026: Book4_MLOps_Part11
## Fixed
- Dated (search snippets): Vertex AI now under Gemini Enterprise Agent Platform; Microsoft Foundry; google-cloud-aiplatform 2.x (generative modules to google-genai); NCv3 and low-priority node retirements; SDK/CLI v1 end dates now past; Feature Store legacy sunset 17 Feb 2027; Model Monitoring v2 preview; DPDP dates.
- Q5: retired NC6s_v3 replaced by NC4as_T4_v3; code re-run, output replaced.
- Q19: "today" moved to 2026-12-24; code and output re-run on aiplatform 2.13.0 and azure-ai-ml 1.36.0.
- Q31: the YAML shown was truncated, so the code could not be reproduced; full file inserted.
- Q32: said the three scripts in one block run separately with different arguments.
- Stars re-rated; header, status and session paths cleaned.
## Added
- No new questions (renames and SDK changes folded into Q1, Q3, Q31).
## Checks
- "stars not sorted": intentional (renumber script).
- --run: 10 failures are blocks that need CLI args, an env var, companion YAML or a local emulator.
- Re-run by hand with those inputs: Q12, Q13, Q28, Q31, Q32 ran as described.
## Unresolved
- Q15 and Q33 (Azurite, GCS emulator) and Q16, Q34 (lab files) not re-run; code unchanged.
- No real Azure or Google call; dated points rest on search snippets. Most outputs keep original library versions.
- Headings are long task-style prompts; not shortened.
