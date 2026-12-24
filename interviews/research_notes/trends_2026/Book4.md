# Trend brief: Book 4 (MLOps / cloud) — 2026-12-24
All evidence is WebSearch snippets; no page was opened. Stars are editor judgement.

## (a) Rising now (ranked)
1. **LLM serving on Kubernetes: vLLM, KServe `LLMInferenceService`, llm-d (now CNCF), prefill/decode disaggregation, KV-cache-aware routing** (Parts 3, 6, 12). https://www.thoughtworks.com/cn/radar/platforms/kserve ; https://tfir.io/cncf-jonathan-bryce-ai-inference-2026/ ; https://www.thecube.net/events/linux-foundation/kubecon-eu-2026/content/Videos/68624e98-929a-435f-bfdf-0d3a99d79f46 . Medium as tech, low as interview frequency.
2. **GPU scheduling with Dynamic Resource Allocation, gang scheduling, Kueue** (Part 3). https://dev.to/thecybersidekick/ai-workloads-are-reshaping-kubernetes-in-2026-gpu-scheduling-mlops-and-the-platform-engineering-553n . Low-medium. Part 3 mentions both.
3. **LLMOps on top of MLOps: prompts, token cost, evals in CI** (Parts 7, 8, 12). https://brainupgrade-in.github.io/blog/posts/llmops-pipeline-kubernetes-2026.html . Low-medium.
4. **AI/data skills demand in India GCCs** (context). https://yourstory.com/enterprise-story/2026/11/gccs-increase-hiring-of-techies-with-ai-data-cybersecurity-skills (Nov 2026). Medium.

## (b) Candidate new questions
- P6 ★★ "TorchServe is archived. You own models on it; how do you choose a replacement and migrate safely?"
- P3 ★★★ "Serve a 70B model on Kubernetes: what breaks with a plain Deployment and HPA, and what do KServe/llm-d add?" (llm-d and KServe mentioned in Part 3; `LLMInferenceService` not found)
- P3 ★★ "ingress-nginx is retired. How do you migrate model-API routing to Gateway API?"
- P7/P12 ★★ "How do you version and gate prompts, model versions and tool definitions together in CI/CD?" (Part 7 Q40 is close: check before adding)
- P12 ★★ "Put an AI gateway in front of several model providers: routing, budgets, fallback, logging." (Part 12 mentions gateways; Book 2 Part 11 Q14 owns it — cross-reference)
- P10 ★★ "What does Amazon Bedrock AgentCore provide, versus self-hosting an agent runtime?" — not searched successfully; verify on AWS docs first (not found in the book).

## (c) Declining or dated — check these (high value)
- **TorchServe**: limited maintenance, repo archived 7 Aug 2025. https://docs.pytorch.org/serve/README.html ; https://github.com/pytorch/serve/issues/3396 . Part 6 Q9, Q11, Q23 mention it with no warning. Down-rank.
- **Vertex AI is now "Gemini Enterprise Agent Platform"** (Cloud Next, Apr 2026). https://cloud.google.com/blog/products/ai-machine-learning/the-new-gemini-enterprise-one-platform-for-agent-development . Part 11 and cross-cloud answers never mention it. Say "Vertex AI (now part of …)".
- **Azure AI Foundry is now "Microsoft Foundry"** (https://www.directionsonmicrosoft.com/reports/foundry-gets-new-name-anthropic-models/, Jan 2026). Azure ML itself: no rename found.
- **ingress-nginx retired**, best-effort maintenance ended Mar 2026. https://www.kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/ . Part 3 Q14 says "check"; state it; also check Parts 2, 6, 10, 11.
- **Airflow 2 end of life 22 Apr 2026**. https://airflow.apache.org/docs/apache-airflow/stable/installation/supported-versions.html ; https://www.astronomer.io/airflow-2-eol/ . Part 5: write Airflow 3 first; Q21 becomes migration.
- **DVC acquired by lakeFS** (Nov 2025), stays open source. https://lakefs.io/blog/lakefs-acquires-dvc/ . Part 4 Q13, Q28, Q33 should say so.
- Not verified, check before stating: W&B ownership (CoreWeave), Tecton (Databricks), MLflow/Feast current versions, SageMaker naming.
- Down-rank (editor judgement): Jenkins comparison, Kubeflow Pipelines internals, Prefect depth, Compose vs Swarm.

## (d) Evidence limits
No 2026 MLOps candidate reports with question lists were found; rising items come from technology news, not interviews. Claim-to-URL mapping relies on search summaries.
