import pandas as pd
import streamlit as st
import numpy as np

from decision_matrix import calculate_decision_matrix, render_decision_matrix
from Decision_Analysis import calculate_decision_analysis, validate_probabilities

ALTS = ["E-Waste", "Plastic", "Organic", "Paper & Cardboard"]
CRITERIA = ["Cost", "Profit", "Risk", "Material", "Demand", "Complexity"]
STATES = ["Strong", "Moderate", "Weak"]
st.set_page_config(page_title="Al Nile Recycling DSS", layout="wide", page_icon="♻️")

if "weights" not in st.session_state:
    st.session_state.weights = [4.0, 5.0, 5.0, 3.0, 2.0, 1.0]
    st.session_state.scores_df = pd.DataFrame(
        [[1,5,2,2,4,1],[4,3,3,4,4,3],[5,2,3,5,3,2],[5,1,5,4,3,5]], index=ALTS, columns=CRITERIA)
    st.session_state.payoff_df = pd.DataFrame(
        [[60,25,-40],[40,20,-5],[30,15,-2],[10,5,-1]], index=ALTS, columns=STATES)
    st.session_state.probs = [0.3, 0.5, 0.2]
    st.session_state.alpha = 0.6

def compute_all():
    s = st.session_state
    try:
        probs_ok = validate_probabilities(s.probs)
        mm = calculate_decision_matrix(ALTS, CRITERIA, s.weights, s.scores_df.values)
        da = calculate_decision_analysis("profit", ALTS, STATES, s.payoff_df.values,
                probabilities=s.probs if probs_ok else None, alpha=s.alpha,
                include_emv=probs_ok, include_laplace=True, include_hurwicz=True)
    except Exception as e:
        st.error(f"Please check the input data: {e}")
        st.stop()
    return mm, da, probs_ok
# def compute_all():
#     s = st.session_state
#     probs_ok = validate_probabilities(s.probs)
#     mm = calculate_decision_matrix(ALTS, CRITERIA, s.weights, s.scores_df.values)
#     da = calculate_decision_analysis("profit", ALTS, STATES, s.payoff_df.values,
#             probabilities=s.probs if probs_ok else None, alpha=s.alpha,
#             include_emv=probs_ok, include_laplace=True, include_hurwicz=True)
#     return mm, da, probs_ok


custom_css = """
<style>
    [data-testid="stSidebar"] {
        background-color: #173F35 !important;
    }
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] p, 
    [data-testid="stSidebar"] label {
        color: white !important;
    }
    [data-testid="stSidebar"] .stRadio > div {
        background-color: transparent;
    }
    [data-testid="stSidebar"] .stRadio label {
        background-color: transparent;
        padding: 10px 15px;
        border-radius: 8px;
        cursor: pointer;
        transition: 0.3s;
    }
    [data-testid="stSidebar"] .stRadio label:hover {
        background-color: #247B55;
    }
    [data-testid="stMetricValue"] {
        color: #173F35;
        font-size: 2.5rem !important;
        font-weight: bold;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2874/2874991.png", width=80)
    st.markdown("<h2 style='text-align: center; color: white;'>Al Nile Recycling</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #a8c9bc;'>Decision Support System</p>", unsafe_allow_html=True)
    st.markdown("---")
    selected_tabs = st.radio(
        "Go to:",
        ["🏠 Overview", "🏢 Company & Problem", "📥 Input Data", "🧮 Decision Matrix", "📊 Decision Analysis", "📋 Final Results"]
    )
    st.markdown("<br><br><br><br>", unsafe_allow_html=True)
    st.markdown("<p style='color: #a8c9bc; font-style: italic;'>Recycle Today...<br>A Greener Tomorrow</p>", unsafe_allow_html=True)
    st.markdown("<br><br><br><br>", unsafe_allow_html=True)
    st.markdown("<p style='color: #a8c9bc; font-style: italic;'>Recycle Today...<br>A Greener Tomorrow</p>", unsafe_allow_html=True)
if selected_tabs ==("🏠 Overview"):
        # st.header("🏠 Overview")
    st.header("Al Nile Recycling – Dashboard")
    mm, da, probs_ok = compute_all()
    best = mm["best"]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Alternatives", 4)
    c2.metric("Criteria", 6)
    c3.metric("Techniques", 2)
    c4.metric("Best Option", best)

    st.subheader("⭐ Key Insights")
    st.markdown(f"- **{best}** has the highest Decision Matrix score ({mm['best_score']:g}).")
    st.markdown(f"- Decision Analysis: EMV → **{' / '.join(da['emv']['winners'])}**, "
                f"Laplace → **{' / '.join(da['laplace']['winners'])}**, "
                f"Hurwicz → **{' / '.join(da['hurwicz']['winners'])}**." if probs_ok else "- Probabilities must sum to 1.")

    st.success(f"Recommended Alternative: **{best}**")

    st.subheader("Project Goals")
    g1, g2, g3, g4 = st.columns(4)
    g1.markdown("♻️ Support Sustainable Business Decisions")
    g2.markdown("📈 Maximize Profit, Minimize Risk")
    g3.markdown("🌍 Promote Recycling in Egypt")
    g4.markdown("🍃 Build a Greener Future")

elif selected_tabs =="🏢 Company & Problem":
    st.header("🏢 Company & Problem")

    col1, col2, col3=st.columns([1.5, 1, 1])
    with col1:
        st.subheader("The Business Problem")
        st.markdown("Al Nile Recycling is a startup based in Giza. Due to limited funding, the company can only build one production line.")
        st.markdown("**Objective:** Choose the best waste type to maximize profit and minimize risk.")
        st.markdown("---")
    with col1:
        st.subheader("Available Alternatives")
        st.markdown("""
        *   **1. E-Waste**
        *   **2. Plastic**
        *   **3. Organic**
        *   **4. Paper**
        """)
        st.markdown("---")
    with col1:
        st.subheader("Decision Criteria")
        st.markdown("""
        *   **C1: Cost**
        *   **C2: Profit**
        *   **C3: Risk**
        *   **C4: Material**
        *   **C5: Demand**
        *   **C6: Complexity**
        """)
    st.markdown("---")
elif selected_tabs == "📥 Input Data":
    st.header("📥 Input Data")
    s = st.session_state

    st.subheader("1. Criteria Weights")
    cols = st.columns(6)
    new_w = []
    for i, col in enumerate(cols):
        with col:
            new_w.append(st.number_input(f"C{i+1}: {CRITERIA[i]}", 0.0, 10.0,
            value=float(s.weights[i]), step=0.5, key=f"w_{i}"))
    s.weights = new_w

    st.subheader("2. Scores (1–5, 5 = best)")
    s.scores_df = st.data_editor(s.scores_df, key="ed_scores", use_container_width=True)

    st.subheader("3. Payoff Table")
    s.payoff_df = st.data_editor(s.payoff_df, key="ed_payoff", use_container_width=True)

    st.subheader("4. Probabilities & Hurwicz α")
    pc = st.columns(3)
    s.probs = [st.number_input(f"P({st_}) ", 0.0, 1.0, value=float(s.probs[i]), step=0.05,
    key=f"p_{i}") for i, st_ in enumerate(STATES)]
    if abs(sum(s.probs) - 1) > 1e-9:
        st.error("Probabilities must sum to 1")
    s.alpha = st.slider("Hurwicz α", 0.0, 1.0, float(s.alpha), 0.05)    

elif selected_tabs == "🧮 Decision Matrix":
    st.title("🧮 Decision Matrix")
    mm, da, probs_ok = compute_all()
    render_decision_matrix(mm)
    
    # st.title("🧮 Decision Matrix Analysis")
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
    #         st.session_state["best_option"] = best_alternative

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
    #     st.divider()


elif selected_tabs == "📊 Decision Analysis":
    st.title("📊 Decision Analysis")
    # def validate_probabilities(probabilities):

    #     try:
    #         p = np.array(probabilities, dtype=float)
    #     except (TypeError, ValueError):
    #         return False

    #     if p.ndim != 1 or len(p) == 0:
    #         return False

    #     if not np.all(np.isfinite(p)):
    #         return False

    #     if np.any(p < 0) or np.any(p > 1):
    #         return False

    #     return bool(np.isclose(p.sum(), 1.0))


    # def validate_alpha(alpha):

    #     try:
    #         alpha = float(alpha)
    #     except (TypeError, ValueError):
    #         return False

    #     return bool(np.isfinite(alpha) and 0 <= alpha <= 1)


    # def validate_decision_data(objective, alternatives, states, matrix):

    #     if objective not in ["profit", "cost"]:
    #         raise ValueError("Objective must be 'profit' or 'cost'.")

    #     if not alternatives or not states:
    #         raise ValueError("Alternatives and states cannot be empty.")

    #     if any(not str(x).strip() for x in alternatives):
    #         raise ValueError("Alternative names cannot be empty.")

    #     if any(not str(x).strip() for x in states):
    #         raise ValueError("State names cannot be empty.")

    #     if len(set(alternatives)) != len(alternatives):
    #         raise ValueError("Alternative names must be unique.")

    #     if len(set(states)) != len(states):
    #         raise ValueError("State names must be unique.")

    #     try:
    #         matrix = np.array(matrix, dtype=float)
    #     except (TypeError, ValueError):
    #         raise ValueError("Matrix must contain numeric values.")

    #     if matrix.ndim != 2:
    #         raise ValueError("Matrix must be two-dimensional.")

    #     if matrix.shape != (len(alternatives), len(states)):
    #         raise ValueError("Matrix dimensions do not match alternatives and states.")

    #     if not np.all(np.isfinite(matrix)):
    #         raise ValueError("Matrix values must be finite numbers.")

    #     return matrix


    # # =====================================================
    # # PART 2: RANKING FUNCTION
    # # =====================================================

    # def rank_alternatives(alternatives, values, higher_is_better):

    #     df = pd.DataFrame({
    #         "Alternative": alternatives,
    #         "Value": values
    #     })

    #     df["Rank"] = df["Value"].rank(
    #         method="min",
    #         ascending=not higher_is_better
    #     ).astype(int)

    #     return df.sort_values("Rank").reset_index(drop=True)


    # # =====================================================
    # # PART 3: DECISION UNDER UNCERTAINTY
    # # =====================================================

    # def calculate_decision_methods(objective, alternatives, states, matrix):

    #     matrix = validate_decision_data(
    #         objective, alternatives, states, matrix
    #     )

    #     if objective == "profit":

    #         optimistic_values = np.max(matrix, axis=1)
    #         pessimistic_values = np.min(matrix, axis=1)

    #         optimistic_best = np.max(optimistic_values)
    #         pessimistic_best = np.max(pessimistic_values)

    #         regret_matrix = np.max(matrix, axis=0) - matrix

    #         optimistic_name = "Maximax"
    #         pessimistic_name = "Maximin"

    #         higher_is_better = True

    #     else:

    #         optimistic_values = np.min(matrix, axis=1)
    #         pessimistic_values = np.max(matrix, axis=1)

    #         optimistic_best = np.min(optimistic_values)
    #         pessimistic_best = np.min(pessimistic_values)

    #         regret_matrix = matrix - np.min(matrix, axis=0)

    #         optimistic_name = "Minimin (Optimistic)"
    #         pessimistic_name = "Minimax (Pessimistic)"

    #         higher_is_better = False

    #     maximum_regrets = np.max(regret_matrix, axis=1)

    #     regret_best = np.min(maximum_regrets)

    #     def winners_of(values, best):

    #         return [
    #             alternatives[i]
    #             for i, value in enumerate(values)
    #             if np.isclose(value, best)
    #         ]

    #     return {

    #         "optimistic_name": optimistic_name,

    #         "pessimistic_name": pessimistic_name,

    #         "optimistic_values": optimistic_values,

    #         "pessimistic_values": pessimistic_values,

    #         "maximum_regrets": maximum_regrets,

    #         "regret_matrix": regret_matrix,

    #         "optimistic_winners": winners_of(
    #             optimistic_values, optimistic_best
    #         ),

    #         "pessimistic_winners": winners_of(
    #             pessimistic_values, pessimistic_best
    #         ),

    #         "minimax_regret_winners": winners_of(
    #             maximum_regrets, regret_best
    #         ),

    #         "optimistic_ranking": rank_alternatives(
    #             alternatives, optimistic_values, higher_is_better
    #         ),

    #         "pessimistic_ranking": rank_alternatives(
    #             alternatives, pessimistic_values, higher_is_better
    #         ),

    #         "regret_ranking": rank_alternatives(
    #             alternatives, maximum_regrets, False
    #         )
    #     }


    # # =====================================================
    # # PART 4: EXPECTED MONETARY VALUE (EMV)
    # # =====================================================

    # def calculate_emv(objective, alternatives, matrix, probabilities):

    #     matrix = np.array(matrix, dtype=float)
    #     probabilities = np.array(probabilities, dtype=float)

    #     if matrix.ndim != 2:
    #         raise ValueError("Matrix must be two-dimensional.")

    #     if matrix.shape[0] != len(alternatives):
    #         raise ValueError("Matrix rows must match alternatives.")

    #     if matrix.shape[1] != len(probabilities):
    #         raise ValueError("Probabilities must match the number of states.")

    #     if not np.all(np.isfinite(matrix)):
    #         raise ValueError("Matrix values must be finite.")

    #     if not validate_probabilities(probabilities):
    #         raise ValueError("Probabilities must be between 0 and 1 and sum to 1.")

    #     emv_values = matrix @ probabilities

    #     higher_is_better = (objective == "profit")

    #     best = (
    #         np.max(emv_values)
    #         if higher_is_better
    #         else np.min(emv_values)
    #     )

    #     winners = [
    #         alternatives[i]
    #         for i, value in enumerate(emv_values)
    #         if np.isclose(value, best)
    #     ]

    #     ranking = rank_alternatives(
    #         alternatives, emv_values, higher_is_better
    #     )

    #     return emv_values, winners, ranking


    # # =====================================================
    # # PART 5: LAPLACE METHOD
    # # =====================================================

    # def calculate_laplace(objective, alternatives, matrix):

    #     matrix = np.array(matrix, dtype=float)

    #     average_values = np.mean(matrix, axis=1)

    #     higher_is_better = (objective == "profit")

    #     best = (
    #         np.max(average_values)
    #         if higher_is_better
    #         else np.min(average_values)
    #     )

    #     winners = [
    #         alternatives[i]
    #         for i, value in enumerate(average_values)
    #         if np.isclose(value, best)
    #     ]

    #     ranking = rank_alternatives(
    #         alternatives, average_values, higher_is_better
    #     )

    #     return average_values, winners, ranking


    # # =====================================================
    # # PART 6: HURWICZ METHOD
    # # =====================================================

    # def calculate_hurwicz(objective, alternatives, matrix, alpha):

    #     matrix = np.array(matrix, dtype=float)

    #     if not validate_alpha(alpha):
    #         raise ValueError("Alpha must be between 0 and 1.")

    #     alpha = float(alpha)

    #     if objective == "profit":

    #         best_case = np.max(matrix, axis=1)
    #         worst_case = np.min(matrix, axis=1)

    #         higher_is_better = True

    #     else:

    #         best_case = np.min(matrix, axis=1)
    #         worst_case = np.max(matrix, axis=1)

    #         higher_is_better = False

    #     hurwicz_values = (
    #         alpha * best_case +
    #         (1 - alpha) * worst_case
    #     )

    #     best = (
    #         np.max(hurwicz_values)
    #         if higher_is_better
    #         else np.min(hurwicz_values)
    #     )

    #     winners = [
    #         alternatives[i]
    #         for i, value in enumerate(hurwicz_values)
    #         if np.isclose(value, best)
    #     ]

    #     ranking = rank_alternatives(
    #         alternatives, hurwicz_values, higher_is_better
    #     )

    #     return hurwicz_values, winners, ranking


    # # =====================================================
    # # PART 7: FORMATTING FUNCTIONS
    # # =====================================================

    # def format_number(x):

    #     x = round(float(x), 2)

    #     text = f"{x:,.0f}" if x.is_integer() else f"{x:,.2f}"

    #     return text.replace(",", "#").replace(".", ",").replace("#", ".")


    # def format_df(df, columns=None):

    #     df = df.copy()

    #     if columns is None:
    #         columns = df.select_dtypes(include=np.number).columns

    #     for col in columns:
    #         df[col] = df[col].map(format_number)

    #     return df


    # # =====================================================
    # # PART 8: MAIN BACKEND FUNCTION
    # # =====================================================

    # def calculate_decision_analysis(
    #     objective,
    #     alternatives,
    #     states,
    #     matrix,
    #     probabilities=None,
    #     alpha=None,
    #     include_emv=False,
    #     include_laplace=True,
    #     include_hurwicz=False
    # ):

    #     matrix = validate_decision_data(
    #         objective,
    #         alternatives,
    #         states,
    #         matrix
    #     )

    #     results = {}

    #     # Basic decision methods

    #     decision_results = calculate_decision_methods(
    #         objective,
    #         alternatives,
    #         states,
    #         matrix
    #     )

    #     results["decision_methods"] = decision_results

    #     # Payoff / Cost Matrix

    #     results["payoff_matrix"] = pd.DataFrame(
    #         matrix,
    #         index=alternatives,
    #         columns=states
    #     )

    #     # Regret Matrix

    #     results["regret_matrix"] = pd.DataFrame(
    #         decision_results["regret_matrix"],
    #         index=alternatives,
    #         columns=states
    #     )

    #     # Decision Results Table

    #     results["decision_table"] = pd.DataFrame({

    #         "Alternative": alternatives,

    #         decision_results["optimistic_name"]:
    #             decision_results["optimistic_values"],

    #         decision_results["pessimistic_name"]:
    #             decision_results["pessimistic_values"],

    #         "Maximum Regret":
    #             decision_results["maximum_regrets"]

    #     })

    #     # EMV

    #     results["emv"] = None

    #     if include_emv:

    #         if probabilities is None:
    #             raise ValueError("Probabilities are required for EMV.")

    #         emv_values, emv_winners, emv_ranking = calculate_emv(
    #             objective,
    #             alternatives,
    #             matrix,
    #             probabilities
    #         )

    #         results["emv"] = {
    #             "values": emv_values,
    #             "winners": emv_winners,
    #             "ranking": emv_ranking
    #         }

    #     # Laplace

    #     results["laplace"] = None

    #     if include_laplace:

    #         laplace_values, laplace_winners, laplace_ranking = calculate_laplace(
    #             objective,
    #             alternatives,
    #             matrix
    #         )

    #         results["laplace"] = {
    #             "values": laplace_values,
    #             "winners": laplace_winners,
    #             "ranking": laplace_ranking
    #         }

    #     # Hurwicz

    #     results["hurwicz"] = None

    #     if include_hurwicz:

    #         if alpha is None:
    #             raise ValueError("Alpha is required for Hurwicz.")

    #         hurwicz_values, hurwicz_winners, hurwicz_ranking = calculate_hurwicz(
    #             objective,
    #             alternatives,
    #             matrix,
    #             alpha
    #         )

    #         results["hurwicz"] = {
    #             "values": hurwicz_values,
    #             "winners": hurwicz_winners,
    #             "ranking": hurwicz_ranking,
    #             "alpha": alpha
    #         }

    #     return results
    mm, da, probs_ok = compute_all()
    if not probs_ok:
        st.warning("Probabilities must sum to 1 – EMV skipped.")

    st.subheader("Payoff Table");  st.dataframe(da["payoff_matrix"])
    st.subheader("Regret Table");  st.dataframe(da["regret_matrix"])

    dm = da["decision_methods"]
    res = pd.DataFrame({
        "Alternative": ALTS,
        "Maximax": dm["optimistic_values"],
        "Maximin": dm["pessimistic_values"],
        "Hurwicz": da["hurwicz"]["values"],
        "Laplace": da["laplace"]["values"],
        "Minimax Regret": dm["maximum_regrets"],
    })
    if da["emv"]:
        res["EMV"] = da["emv"]["values"]
    st.subheader("Results")
    st.dataframe(res.round(2), hide_index=True)

    st.subheader("Best Alternative per Method")
    st.write("Maximax:", dm["optimistic_winners"], "| Maximin:", dm["pessimistic_winners"],
    "| Hurwicz:", da["hurwicz"]["winners"], "| Laplace:", da["laplace"]["winners"],
    "| Minimax Regret:", dm["minimax_regret_winners"],
    "| EMV:", da["emv"]["winners"] if da["emv"] else "-")
    # alts = ["E-Waste", "Plastic", "Organic", "Paper"]
    # states = ["Strong", "Moderate", "Weak"]
    
    # st.subheader("Payoff Table")
    # initial_data = [[60, 25, -40], [40, 20, -5], [30, 15, -2], [10, 5, -1]]
    # df = pd.DataFrame(initial_data, columns=states)
    # df.insert(0, "Alternative", alts)
    # edited_df = st.data_editor(df, hide_index=True)
    
    # st.subheader("Probabilities")
    # p1 = st.number_input("Strong", value=0.3)
    # p2 = st.number_input("Moderate", value=0.5)
    # p3 = st.number_input("Weak", value=0.2)
    
    # if st.button("Calculate"):
    #     matrix = edited_df.drop(columns=["Alternative"]).values
        
    #     results = calculate_decision_analysis(
    #         objective="profit",
    #         alternatives=alts,
    #         states=states,
    #         matrix=matrix,
    #         probabilities=[p1, p2, p3],
    #         include_emv=True,
    #         include_laplace=True,
    #         include_hurwicz=False
    #     )
        
    #     st.subheader("Results")
    #     st.dataframe(results["decision_table"], hide_index=True)
        
    #     if results["emv"]:
    #         st.write("EMV Values:")
    #         emv_df = pd.DataFrame({
    #             "Alternative": alts,
    #             "EMV": results["emv"]["values"]
    #         })
    #         st.dataframe(emv_df, hide_index=True)
    #         best_emv_idx = np.argmax(results["emv"]["values"])
    #         st.session_state["best_option"] = alts[best_emv_idx]

elif selected_tabs == "📋 Final Results":
    st.title("📋 Final Results")