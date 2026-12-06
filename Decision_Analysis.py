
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


def format_number(x):
    """350000 -> '350.000' | 1234.5 -> '1.234,50' (dot = thousands, comma = decimals)."""
    x = round(float(x), 2)   # removes tiny floating-point errors
    text = f"{x:,.0f}" if x.is_integer() else f"{x:,.2f}"
    return text.replace(",", "#").replace(".", ",").replace("#", ".")


def format_df(df, columns=None):
    """Returns a copy of df with the number columns formatted for display only."""
    df = df.copy()
    for col in (columns if columns is not None else df.columns):
        df[col] = df[col].map(format_number)
    return df


# =====================================================
# PART 2: TERMINAL INTERFACE (for testing only)
# =====================================================

def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))
            if value > 0:
                return value
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid integer.")


def get_number(message):
    while True:
        try:
            value = float(input(message))
            if np.isfinite(value):
                return value
            print("Please enter a finite number.")
        except ValueError:
            print("Please enter a valid number.")


def get_choice(message, choices):
    while True:
        value = input(message).strip().lower()
        if value in choices:
            return value
        print("Invalid choice. Please try again.")


def get_names(label, count):
    names = []
    while len(names) < count:
        name = input(f"Enter name of {label} {len(names) + 1}: ").strip()
        if not name:
            print("Name cannot be empty.")
        elif name in names:
            print("Name already used. Choose a different one.")
        else:
            names.append(name)
    return names


def get_project_data():
    print("=" * 50)
    print("       DECISION ANALYSIS SYSTEM")
    print("=" * 50)

    objective = get_choice("\nChoose objective (profit / cost): ", ["profit", "cost"])

    n_alt = get_positive_integer("\nEnter number of alternatives: ")
    alternatives = get_names("Alternative", n_alt)

    n_states = get_positive_integer("\nEnter number of states of nature: ")
    states = get_names("State", n_states)

    print("\nEnter Payoff / Cost values:")
    matrix = []
    for alternative in alternatives:
        print(f"\n{alternative}")
        matrix.append([get_number(f"Enter value for {s}: ") for s in states])

    return objective, alternatives, states, np.array(matrix, dtype=float)


def get_probabilities(states):
    print("\nEnter probability for each state:")
    while True:
        probabilities = [
            get_number(f"Probability of {s} (0 to 1): ") for s in states
        ]
        if validate_probabilities(probabilities):
            return probabilities
        print("\nProbabilities must be between 0 and 1 and sum to 1. Try again.\n")


def get_alpha():
    while True:
        alpha = get_number("Coefficient of optimism alpha (0 to 1): ")
        if validate_alpha(alpha):
            return alpha
        print("Alpha must be between 0 and 1.")


def display_results(objective, alternatives, states, matrix, results,
                    emv=None, laplace=None, hurwicz=None, alpha=None):
    print("\n" + "=" * 50)
    print("             PAYOFF TABLE")
    print("=" * 50)
    print(format_df(pd.DataFrame(matrix, index=alternatives, columns=states)).to_string())

    print("\n" + "=" * 50)
    print("             REGRET TABLE")
    print("=" * 50)
    print(format_df(pd.DataFrame(results["regret_matrix"], index=alternatives, columns=states)).to_string())

    opt = results["optimistic_name"]
    pes = results["pessimistic_name"]

    print("\n" + "=" * 50)
    print("          DECISION ANALYSIS RESULTS")
    print("=" * 50)
    decision_df = pd.DataFrame({
        "Alternative": alternatives,
        opt: results["optimistic_values"],
        pes: results["pessimistic_values"],
        "Maximum Regret": results["maximum_regrets"],
    })
    print(format_df(decision_df, [opt, pes, "Maximum Regret"]).to_string(index=False))

    print("\n--- Recommendations ---")
    print(opt, ":", ", ".join(results["optimistic_winners"]))
    print(pes, ":", ", ".join(results["pessimistic_winners"]))
    print("Minimax Regret:", ", ".join(results["minimax_regret_winners"]))

    for title, key in [
        (opt, "optimistic_ranking"),
        (pes, "pessimistic_ranking"),
        ("Minimax Regret", "regret_ranking"),
    ]:
        print(f"\n--- Ranking by {title} ---")
        print(format_df(results[key], ["Value"]).to_string(index=False))

    if emv is not None:
        emv_values, emv_winners, emv_ranking = emv
        print("\n" + "=" * 50)
        print("             EMV RESULTS")
        print("=" * 50)
        emv_table = format_df(emv_ranking, ["Value"]).rename(columns={"Value": "EMV"})
        print(emv_table.to_string(index=False))
        print("\nBest EMV Alternative:", ", ".join(emv_winners))

    if laplace is not None:
        _, laplace_winners, laplace_ranking = laplace
        print("\n" + "=" * 50)
        print("        LAPLACE (EQUALLY LIKELY) RESULTS")
        print("=" * 50)
        laplace_table = format_df(laplace_ranking, ["Value"]).rename(columns={"Value": "Average"})
        print(laplace_table.to_string(index=False))
        print("\nBest Laplace Alternative:", ", ".join(laplace_winners))

    if hurwicz is not None:
        _, hurwicz_winners, hurwicz_ranking = hurwicz
        print("\n" + "=" * 50)
        print(f"        HURWICZ RESULTS (alpha = {alpha})")
        print("=" * 50)
        hurwicz_table = format_df(hurwicz_ranking, ["Value"]).rename(columns={"Value": "Hurwicz"})
        print(hurwicz_table.to_string(index=False))
        print("\nBest Hurwicz Alternative:", ", ".join(hurwicz_winners))


def main():
    objective, alternatives, states, matrix = get_project_data()

    results = calculate_decision_methods(objective, alternatives, states, matrix)

    emv = None
    print("\nDo you want to calculate EMV?")
    if get_choice("Enter yes or no: ", ["yes", "no"]) == "yes":
        probabilities = get_probabilities(states)
        emv = calculate_emv(objective, alternatives, matrix, probabilities)

    laplace = calculate_laplace(objective, alternatives, matrix)

    hurwicz = None
    alpha = None
    print("\nDo you want to calculate Hurwicz?")
    if get_choice("Enter yes or no: ", ["yes", "no"]) == "yes":
        alpha = get_alpha()
        hurwicz = calculate_hurwicz(objective, alternatives, matrix, alpha)

    display_results(objective, alternatives, states, matrix, results,
                    emv, laplace, hurwicz, alpha)
    print("\nDecision Analysis Completed Successfully!")


if __name__ == "__main__":
    main()