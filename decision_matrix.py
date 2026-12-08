import numpy as np
import pandas as pd
import streamlit as st


# =====================================================
# PART 1: CALCULATION 
# =====================================================

def calculate_decision_matrix(
    alternatives,
    criteria,
    weights,
    scores,
    reverse_criteria=None,
    scale_min=1,
    scale_max=5,
):
    """
    Weighted scoring decision matrix.

    alternatives     : list of names                       (rows)
    criteria         : list of names                       (columns)
    weights          : list of numbers, one per criterion
    scores           : 2D list/array [alternative][criterion], scale 1-5
    reverse_criteria : optional list of criterion names where a LOWER raw
    score is better (e.g. real cost values rated 1-5 where
    5 = most expensive). Their score is flipped.
    In the project data the scores are already rated as
    "5 = best" (5 = cheap, 5 = low risk), so leave it None.
    """
    scores = np.array(scores, dtype=float)
    weights = np.array(weights, dtype=float)

    if scores.shape != (len(alternatives), len(criteria)):
        raise ValueError("Scores shape does not match alternatives x criteria.")
    if len(weights) != len(criteria):
        raise ValueError("Number of weights must match number of criteria.")
    if any(not str(n).strip() for n in list(alternatives) + list(criteria)):
        raise ValueError("Please enter all alternative and criterion names.")
    if np.any(weights < 0):
        raise ValueError("Weights cannot be negative.")
    if weights.sum() == 0:
        raise ValueError("At least one weight must be greater than zero.")
    if np.any(scores < scale_min) or np.any(scores > scale_max):
        raise ValueError(f"Scores must be between {scale_min} and {scale_max}.")

    # Flip the criteria where "lower is better"
    adjusted = scores.copy()
    for j, c in enumerate(criteria):
        if reverse_criteria and c in reverse_criteria:
            adjusted[:, j] = (scale_min + scale_max) - adjusted[:, j]

    weighted = adjusted * weights            # score x weight
    total = weighted.sum(axis=1)             # total per alternative
    normalized = total / weights.sum()       # same ranking, scale 1-5

    ranking = pd.DataFrame({
        "Alternative": alternatives,
        "Total Weighted Score": total,
        "Normalized (1-5)": normalized,
    })
    ranking["Rank"] = ranking["Total Weighted Score"].rank(
        method="min", ascending=False
    ).astype(int)
    ranking = ranking.sort_values("Rank").reset_index(drop=True)

    best_value = total.max()
    winners = [a for a, t in zip(alternatives, total) if np.isclose(t, best_value)]

    return {
        "scores_df": pd.DataFrame(scores, index=alternatives, columns=criteria),
        "weighted_df": pd.DataFrame(weighted, index=alternatives, columns=criteria),
        "weights": weights,
        "ranking": ranking,
        "winners": winners,
        "best": winners[0],
        "best_score": float(best_value),
    }


# =====================================================
# PART 2: DISPLAY (Streamlit)
# =====================================================

def render_decision_matrix(result):
    st.subheader("Weights")
    w_df = pd.DataFrame(
        [result["weights"]], columns=result["scores_df"].columns, index=["Weight"]
    )
    st.dataframe(w_df, use_container_width=True)

    st.subheader("Raw Scores (1-5)")
    st.dataframe(result["scores_df"], use_container_width=True)

    st.subheader("Weighted Scores (score x weight)")
    wd = result["weighted_df"].copy()
    wd["Total"] = wd.sum(axis=1)
    st.dataframe(wd, use_container_width=True)

    st.subheader("Final Ranking")
    st.dataframe(result["ranking"], use_container_width=True, hide_index=True)

    st.success(f"🏆 Best Alternative: {' / '.join(result['winners'])}")

    st.subheader("Alternative Comparison")
    st.bar_chart(result["ranking"].set_index("Alternative")["Total Weighted Score"])

    csv = result["ranking"].to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "Download Results",
        data=csv,
        file_name="decision_matrix_results.csv",
        mime="text/csv",
    )

# import streamlit as st
# import numpy as np
# import pandas as pd

# # Page Configuration
# st.set_page_config(
#     page_title="Decision Matrix",
#     page_icon="📊",
#     layout="wide"
# )

# Title
# st.title("📊 Decision Matrix Analysis")
# st.write("Evaluate alternatives and select the best decision based on weighted criteria.")

# st.divider()

# # 1. Number of Alternatives and Criteria
# st.header("1. Define Alternatives and Criteria")

# col1, col2 = st.columns(2)

# with col1:
#     num_alternatives = st.number_input(
#         "Number of Alternatives",
#         min_value=1,
#         max_value=20,
#         value=3,
#         step=1
#     )

# with col2:
#     num_criteria = st.number_input(
#         "Number of Criteria",
#         min_value=1,
#         max_value=20,
#         value=3,
#         step=1
#     )

# # 2. Input Data
# with st.form("decision_matrix_form"):

#     st.subheader("2. Enter Alternative Names")

#     alternatives = []

#     for i in range(int(num_alternatives)):
#         name = st.text_input(
#             f"Alternative {i + 1}",
#             value=f"Alternative {i + 1}",
#             key=f"alt_{i}"
#         )
#         alternatives.append(name)

#     st.divider()

#     st.subheader("3. Enter Criteria Names and Weights")

#     criteria = []
#     weights = []

#     for i in range(int(num_criteria)):

#         col1, col2 = st.columns(2)

#         with col1:
#             criterion = st.text_input(
#                 f"Criterion {i + 1}",
#                 value=f"Criterion {i + 1}",
#                 key=f"criterion_{i}"
#             )
#             criteria.append(criterion)

#         with col2:
#             weight = st.number_input(
#                 f"Weight for Criterion {i + 1}",
#                 min_value=0.0,
#                 value=1.0,
#                 step=0.1,
#                 key=f"weight_{i}"
#             )
#             weights.append(weight)

#     st.divider()

#     # 4. Alternative Scores
#     st.subheader("4. Enter Alternative Scores")

#     scores = []

#     for i, alternative in enumerate(alternatives):

#         st.write(f"{alternative}")

#         row = []
#         columns = st.columns(int(num_criteria))

#         for j, criterion in enumerate(criteria):

#             with columns[j]:
#                 score = st.number_input(
#                     criterion,
#                     min_value=1.0,
#                     max_value=5.0,
#                     value=3.0,
#                     step=1.0,
#                     key=f"score_{i}_{j}"
#                 )

#                 row.append(score)

#         scores.append(row)

#     st.divider()

#     submit = st.form_submit_button(
#         "Calculate Best Alternative",
#         use_container_width=True
#     )

# # 5. Calculate Results
# if submit:

#     if any(not name.strip() for name in alternatives + criteria):
#         st.error("Please enter all alternative and criterion names.")

#     elif sum(weights) == 0:
#         st.error("At least one weight must be greater than zero.")

#     else:

#         weights = np.array(weights)
#         scores = np.array(scores)

#         # Weighted Scores
#         weighted_scores = scores * weights

#         # Total Scores
#         total_scores = weighted_scores.sum(axis=1)

#         # Results DataFrame
#         results = pd.DataFrame({
#             "Alternative": alternatives,
#             "Total Weighted Score": total_scores
#         })

#         results = results.sort_values(
#             by="Total Weighted Score",
#             ascending=False
#         ).reset_index(drop=True)

#         results["Rank"] = results.index + 1

#         # Display Results
#         st.divider()
#         st.header("5. Decision Matrix Results")

#         st.subheader("Scores Matrix")

#         scores_df = pd.DataFrame(
#             scores,
#             columns=criteria,
#             index=alternatives
#         )

#         st.dataframe(scores_df, use_container_width=True)

#         st.subheader("Final Ranking")

#         st.dataframe(
#             results,
#             use_container_width=True,
#             hide_index=True
#         )

#         # Best Alternative
#         best_alternative = results.iloc[0]["Alternative"]
#         st.success(f"🏆 Best Alternative: {best_alternative}")

#         # Chart
#         st.subheader("Alternative Comparison")

#         st.bar_chart(
#             results.set_index("Alternative")["Total Weighted Score"]
#         )

#         # Download Results
#         csv = results.to_csv(index=False).encode("utf-8-sig")

#         st.download_button(
#             label="Download Results",
#             data=csv,
#             file_name="decision_matrix_results.csv",
#             mime="text/csv"
#         )