# ML Metrics From Scratch: ROC & AUC

This repo implements ROC curve points and AUC from scratch (no sklearn for the core logic).

## Why this exists
- ROC shows how model behavior changes as you loosen/tighten the rule for predicting "yes".
- AUC measures ranking quality (probability a random positive is scored higher than a random negative).
- High AUC can still mislead if you ignore threshold choice and error costs.

## Files
- `roc_from_scratch.py` — ROC points + AUC (pairwise interpretation)
- `reflection.md` — learning notes and corrections
