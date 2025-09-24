def top3(scores):
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top3 = sorted_scores[:3]

    return top3

