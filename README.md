# Reflection — ROC/AUC From Scratch

ROC is a process: as you loosen or tighten the rule for predicting "yes", you trade off catching real positives versus creating false alarms.

AUC clicked as a ranking probability: the chance a random positive example is scored higher than a random negative example.

Key correction:
- When the threshold increases, false negatives increase (more real positives get flipped to "no").

Big takeaway:
Understanding code is not the same as being able to rebuild it. I rebuilt ROC/AUC logic step-by-step to own it.
