## ML Metrics From Scratch
A from-scratch implementation of core machine learning evaluation metrics to understand how model performance is measured, interpreted, and misused in real systems.

This project focuses on building metrics manually—without relying on libraries—to develop a first-principles understanding of model evaluation.

## Purpose
Most practitioners use metrics through libraries like sklearn without understanding how they are computed or when they fail.

This project answers:

- What does accuracy actually measure?
- When does accuracy become misleading?
- How are precision and recall computed at a low level?
- What does ROC-AUC represent geometrically?
- How do thresholds affect decisions, not just scores?
- By implementing these metrics from scratch, this repository builds intuition for evaluation, calibration, and decision-making.

## What This Repo Covers
Classification Metrics
- Accuracy
- Precision
- Recall
- F1 Score
  
Threshold-Based Evaluation
- Confusion Matrix construction
- Threshold tuning and decision boundaries
- Trade-offs between precision and recall

Ranking & Probability Metrics
- ROC Curve
- AUC (Area Under Curve)
All implementations avoid high-level metric utilities to expose the underlying logic.

## Why This Matters
Evaluation is not just about scoring models—it directly impacts real-world decisions.

For example:
- A high accuracy model may fail completely on imbalanced data
- A poorly chosen threshold can create unsafe decisions
- ROC-AUC can look strong while actual decision performance is weak
  
Understanding these trade-offs is critical when moving from:
- model development → decision systems

## Example: Confusion Matrix Logic
All classification metrics are derived from four core counts:
- True Positives (TP)
- False Positives (FP)
- True Negatives (TN)
- False Negatives (FN)
These values form the foundation for all higher-level metrics.

## Key Insight
Metrics do not evaluate models—they evaluate decisions under a threshold.

This distinction is critical:
- Models output probabilities
- Systems make decisions
This project bridges that gap.

## Repository Structure
metrics/        # from-scratch implementations  
notebooks/      # experiments and validation  
tests/          # sanity checks against known outputs

## Limitations
This project focuses on conceptual clarity and correctness, not performance optimization.

It does not include:
- large-scale benchmarking
- distributed computation
- advanced calibration techniques (planned extension)

## Relationship to Other Work
This repository connects directly to decision systems.

It informs:
- threshold selection
- probability interpretation
- evaluation of model-driven decisions
It is used as a foundation for systems like the Minutes Extension ML System, where probabilities are converted into real-world actions.

## Key Takeaway
Strong ML systems are not built on models alone—they are built on correct evaluation and decision logic.

Understanding metrics from first principles is what allows you to:
- detect misleading performance
- design better thresholds
- build safer systems

