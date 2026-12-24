# Book 1 Part 08 — 2026 review (2026-12-24)

## Fixed
- Header: removed stale "questions only / Wave B pending" and dedupe lines; counts and date updated.
- Q36: fastai embedding-size rule corrected (cap 600, not 50); code and example updated and rerun.
- Q42: removed the wrong claim that parity needs 2^n units in a shallow net; replaced with the tent-map depth example.
- Q35: tabular foundation models updated (TabPFN weights 2.5+ non-commercial per search snippets); link to Part 4 Q33.
- Q10: Muon follow-up (torch.optim.Muon checked in installed torch 2.16). Q6: inference_mode. Q45: FSDP API names.
- Stars: Q19, Q40 to 3; Q55 to 2; Q42 to 1.
- All runnable blocks executed with torch 2.16 (CPU); printed outputs match the text.

## Added
- Q59 slow training / low GPU utilisation (profile first). Code executed; timings vary by machine.

## Unresolved / not verified
- Q41 first block is deliberately buggy (labelled not executed); Q45 DDP sketch needs multiple GPUs (labelled). Both fail in checks.py by design.
- Q40 CUDA GradScaler loop not executed (no GPU). Company/interview-report tags not re-verified.
- checks.py "stars not sorted" expected until renumber.py runs.
