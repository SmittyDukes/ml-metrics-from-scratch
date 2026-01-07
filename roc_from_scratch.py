def roc_points(y_true, y_score):
    pairs = list(zip(y_score, y_true))
    pairs_sorted = sorted(pairs, reverse=True)

    P = sum(y_true)
    N = len(y_true) - P

    tp = 0
    fp = 0

    tpr_list = []
    fpr_list = []

    for score, label in pairs_sorted:
        if label == 1:
            tp += 1
        else:
            fp += 1

        tpr = tp / P
        fpr = fp / N

        tpr_list.append(tpr)
        fpr_list.append(fpr)

    return fpr_list, tpr_list


def auc_pairwise(y_true, y_score):
    pos_scores = [s for s, y in zip(y_score, y_true) if y == 1]
    neg_scores = [s for s, y in zip(y_score, y_true) if y == 0]

    wins = 0
    ties = 0
    total = 0

    for ps in pos_scores:
        for ns in neg_scores:
            total += 1
            if ps > ns:
                wins += 1
            elif ps == ns:
                ties += 1

    return (wins + 0.5 * ties) / total


if __name__ == "__main__":
    y_true  = [1, 0, 1, 0, 1, 0, 0, 1]
    y_score = [0.90, 0.80, 0.70, 0.65, 0.40, 0.35, 0.20, 0.10]

    fpr, tpr = roc_points(y_true, y_score)
    print("FPR:", fpr)
    print("TPR:", tpr)
    print("AUC (pairwise):", auc_pairwise(y_true, y_score))
