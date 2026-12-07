import numpy as np
import pandas as pd

# =====================================================
# PART 1: CALCULATION FUNCTIONS (used by Streamlit app)
# =====================================================

def calculate_decision_methods(objective, alternatives, states, matrix):
    """
    objective    : "profit" (maximize) or "cost" (minimize)
    alternatives : list of names
    states       : list of names
    matrix       : 2D numpy array (rows = alternatives, columns = states)

    Returns a dict with values, winners, regret matrix, and rankings.
    """
    matrix = np.array(matrix, dtype=float)

    if objective == "profit":
        optimistic_values = np.max(matrix, axis=1)    # Maximax
        pessimistic_values = np.min(matrix, axis=1)   # Maximin
        optimistic_best = np.max(optimistic_values)
        pessimistic_best = np.max(pessimistic_values)
        regret_matrix = np.max(matrix, axis=0) - matrix
        optimistic_name = "Maximax"
        pessimistic_name = "Maximin"
        higher_is_better = True
    else:
        optimistic_values = np.min(matrix, axis=1)    # Minimin
        pessimistic_values = np.max(matrix, axis=1)   # Minimax
        optimistic_best = np.min(optimistic_values)
        pessimistic_best = np.min(pessimistic_values)
        regret_matrix = matrix - np.min(matrix, axis=0)
        optimistic_name = "Minimin (Optimistic)"
        pessimistic_name = "Minimax (Pessimistic)"
        higher_is_better = False

    maximum_regrets = np.max(regret_matrix, axis=1)
    regret_best = np.min(maximum_regrets)

    def winners_of(values, best):
        return [alternatives[i] for i, v in enumerate(values) if np.isclose(v, best)]

    return {
        "optimistic_name": optimistic_name,
        "pessimistic_name": pessimistic_name,
        "optimistic_values": optimistic_values,
        "pessimistic_values": pessimistic_values,
        "maximum_regrets": maximum_regrets,
        "regret_matrix": regret_matrix,
        "optimistic_winners": winners_of(optimistic_values, optimistic_best),
        "pessimistic_winners": winners_of(pessimistic_values, pessimistic_best),
        "minimax_regret_winners": winners_of(maximum_regrets, regret_best),
        "optimistic_ranking": rank_alternatives(alternatives, optimistic_values, higher_is_better),
        "pessimistic_ranking": rank_alternatives(alternatives, pessimistic_values, higher_is_better),
        "regret_ranking": rank_alternatives(alternatives, maximum_regrets, False),
    }


def validate_probabilities(probabilities):
    """True if every probability is in [0, 1] and they sum to 1."""
    p = np.array(probabilities, dtype=float)
    if not np.all(np.isfinite(p)):
        return False
    if np.any(p < 0) or np.any(p > 1):
        return False
    return bool(np.isclose(p.sum(), 1.0))


def calculate_emv(objective, alternatives, matrix, probabilities):
    """Returns (emv_values, winners, ranking_dataframe)."""
    matrix = np.array(matrix, dtype=float)
    probabilities = np.array(probabilities, dtype=float)

    emv_values = matrix @ probabilities

    higher_is_better = (objective == "profit")
    best = np.max(emv_values) if higher_is_better else np.min(emv_values)

    winners = [
        alternatives[i]
        for i, v in enumerate(emv_values)
        if np.isclose(v, best)
    ]
    ranking = rank_alternatives(alternatives, emv_values, higher_is_better)

    return emv_values, winners, ranking


def calculate_laplace(objective, alternatives, matrix):
    """Laplace (Equally Likely): every state has the same probability.
    Returns (average_values, winners, ranking_dataframe)."""
    matrix = np.array(matrix, dtype=float)
    average_values = np.mean(matrix, axis=1)

    higher_is_better = (objective == "profit")
    best = np.max(average_values) if higher_is_better else np.min(average_values)

    winners = [
        alternatives[i]
        for i, v in enumerate(average_values)
        if np.isclose(v, best)
    ]
    ranking = rank_alternatives(alternatives, average_values, higher_is_better)

    return average_values, winners, ranking


def validate_alpha(alpha):
    """True if alpha (coefficient of optimism) is a number between 0 and 1."""
    try:
        alpha = float(alpha)
    except (TypeError, ValueError):
        return False
    return bool(np.isfinite(alpha) and 0 <= alpha <= 1)


def calculate_hurwicz(objective, alternatives, matrix, alpha):
    """Hurwicz: alpha * (best outcome) + (1 - alpha) * (worst outcome).
    alpha = coefficient of optimism (0 = pessimist, 1 = optimist).
    Returns (hurwicz_values, winners, ranking_dataframe)."""
    matrix = np.array(matrix, dtype=float)

    if objective == "profit":
        best_case = np.max(matrix, axis=1)
        worst_case = np.min(matrix, axis=1)
        higher_is_better = True
    else:
        best_case = np.min(matrix, axis=1)
        worst_case = np.max(matrix, axis=1)
        higher_is_better = False

    hurwicz_values = alpha * best_case + (1 - alpha) * worst_case

    best = np.max(hurwicz_values) if higher_is_better else np.min(hurwicz_values)
    winners = [
        alternatives[i]
        for i, v in enumerate(hurwicz_values)
        if np.isclose(v, best)
    ]
    ranking = rank_alternatives(alternatives, hurwicz_values, higher_is_better)

    return hurwicz_values, winners, ranking


def rank_alternatives(alternatives, values, higher_is_better):
    """Returns a DataFrame sorted from best (Rank 1) to worst."""
    df = pd.DataFrame({"Alternative": alternatives, "Value": values})
    df["Rank"] = df["Value"].rank(
        method="min",
        ascending=not higher_is_better
    ).astype(int)
    return df.sort_values("Rank").reset_index(drop=True)