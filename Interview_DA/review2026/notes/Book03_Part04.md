# Book03_Part04 review (2026-12-24)
## Fixed
- 5 broken code fences ("Alternative:" and the fence on one line).
- Q36 alternative code failed after set_index (comment now says when it applies).
- pyarrow changes two shown outputs (unique, memory_usage): noted in the answers.
- Invisible BOM character made visible; cross-references wrapped.
- Re-rated: Q75 Copy-on-Write and Q58 loc update 1 to 2 stars; Q32 2 to 1.
## Added
- Q76: why `dtype == object` stops finding text columns on pandas 3.0 (run with and without pyarrow).
## Unresolved
- pandas 2.x behaviour not run (labelled "from memory" in answers).
