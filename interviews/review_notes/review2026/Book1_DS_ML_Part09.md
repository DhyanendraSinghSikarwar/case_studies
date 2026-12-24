# Book 1 Part 09 — 2026 review (2026-12-24)

## Fixed
- Header counts/date; removed stale dedupe line.
- Q9 Trainer code updated for transformers 5.x (processing_class, fractional warmup_steps, save_strategy); ModernBERT added (also Q28).
- Dated items: Q19 embedding models/MTEB; Q25 SAM 3, RT-DETR/RF-DETR; Q32 NMS-free YOLO; Q50 DINOv3, SigLIP 2; Q30 temperature support; Q48 DPDP timing and EU AI Act postponement.
- "library not installed" notes reworded (model downloads blocked); Q8 link to Book 2 Part 1 Q13.
- Stars: Q21, Q30 to 3; Q39, Q40, Q45, Q49 to 2; Q3, Q4, Q12 to 2; Q22 to 1.
- All runnable blocks executed; printed outputs match the text.

## Added
- Q53 VLM vs own vision model (code executed; cost units are placeholders).

## Unresolved / not verified
- Q9 Trainer block not executed (huggingface.co blocked); only TrainingArguments construction was checked.
- Model names/dates come from search snippets and prior knowledge; company/interview-report tags not re-verified.
- Q47 uses torch.ao quantization (deprecated, moving to torchao); runs on torch 2.16 with a warning.
