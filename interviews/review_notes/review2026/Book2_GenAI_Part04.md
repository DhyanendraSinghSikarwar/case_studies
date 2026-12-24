# Review 2026-12-24: Book2_GenAI_Part04 (fine-tuning, LoRA, distillation)

## Fixed
- LoRA learning-rate guidance (about 10x full FT, 2e-4 vs 2e-5); "LoRA Without Regret" findings added (Q4, Q38).
- Q13: merging into a 4-bit base is supported by PEFT but rounded; title and answer corrected.
- Q16 adapter storage figure (about 80 MB each for all-linear r=16 on 7B); Q22 code: removed dead lines and a wrong comment.
- Q30, Q18, Q20 output blocks now match a fresh run; Q30 text updated (epochs 354/454).
- Missing output blocks added (Q28, Q37-Q39, Q41-Q43, Q45-Q47).
- Dated: TRL v1.0, OpenAI self-serve fine-tuning shutdown (Q33), DeepSeek-R1 distillation (Q39), on-policy distillation (Q24).
- "Prep article" and "docs opened on" wording removed; B1Pxx cross-references converted.
- Stars: Q39 1 to 2.

## Added
- Q48: SFT vs DPO vs reinforcement fine-tuning (toy code, run).

## Unresolved
- From search snippets only, pages not opened: vendor service status, TRL defaults, published results.
- From memory and hedged: Biderman et al. 2024 (Q16), LIMA details (Q40).
- checks.py: "stars not sorted" is expected until the reorder script runs. Q8 can hit the 90 s timeout under parallel load
  (about 50 s alone on one thread); its output matched with a longer timeout.
