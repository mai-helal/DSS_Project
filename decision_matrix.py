
import numpy as np
import pandas as pd
#================================================================#
# 1. Get number of alternatives
#================================================================#
num_alternatives = int(input("Enter number of alternatives: "))
alternatives = []
for i in range(num_alternatives):
    name = input(f"Enter alternative {i + 1} name: ")
    alternatives.append(name)
#===============================================================#    
# 2. Get number of criteria
#================================================================#
num_criteria = int(input("\nEnter number of criteria: "))
criteria = []
for i in range(num_criteria):
    name = input(f"Enter criterion {i + 1} name: ")
    criteria.append(name)
#============================================================#
# 3. Get criteria weights
#============================================================#
print("\nEnter Criteria Weights:")
weights = []
for criterion in criteria:
    while True:
        weight = float(input(f"Enter weight for {criterion}: "))
        if weight >= 0:
            weights.append(weight)
            break
        else:
            print("Weight cannot be negative.")
weights = np.array(weights)
if weights.sum() == 0:
    print("Error: At least one weight must be greater than zero.")
    raise SystemExit
#===============================================================#
# 4. Get alternative scores
#================================================================#
scores = []
for alternative in alternatives:
    print(f"\nEnter scores for {alternative} (from 1 to 5):")

    row = []

    for criterion in criteria:
        while True:
            score = float(input(f"{criterion}: "))

            if 1 <= score <= 5:
                row.append(score)
                break
            else:
                print("Score must be between 1 and 5.")

    scores.append(row)
scores = np.array(scores)
#======================================================#
# 5. Calculate weighted scores
#======================================================#
weighted_scores = scores * weights
#======================================================#
# 6. Calculate total scores
#======================================================#
total_scores = weighted_scores.sum(axis=1)
#=====================================================#
# 7. Display results
#======================================================#
results = pd.DataFrame({
    "Alternative": alternatives,
    "Total Weighted Score": total_scores
})

results = results.sort_values(
    by="Total Weighted Score",
    ascending=False
).reset_index(drop=True)

results["Rank"] = results.index + 1
#===================================================#
# 8. Display final decision matrix
#===================================================#
print("\nFinal Decision Matrix Results:")
print(results.to_string(index=False))
#====================================================#
# 9. Display best alternative
#====================================================#
print("\nBest Alternative:", results.iloc[0]["Alternative"])
