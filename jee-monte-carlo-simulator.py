import numpy as np
import matplotlib.pyplot as plt

# --- Monte Carlo Configuration ---
simulations = 5000  # Increased for smoother statistical distribution

known_correct = int(input("Enter definitely correct questions: "))
marks_known = 4
known2 = int(input("Enter questions where 2 options were eliminated: "))
known1 = int(input("Enter questions where 1 option was eliminated: "))
known0 = int(input("Enter questions that are pure guesses: "))

# Configuration array: (number of questions, probability of being correct, marks if correct, penalty if wrong)
questions_setup = [
    (known2, 1/2, 4, -1),   # 50% probability
    (known1, 1/3, 4, -1),   # 33.3% probability
    (known0, 1/4, 4, -1),   # 25% probability
]

scores = []
for _ in range(simulations):
    total = known_correct * marks_known
    for num_q, p_correct, mark_c, mark_w in questions_setup:
        if num_q > 0:
            # Vectorized random choice sampling based on conditional probabilities
            outcomes = np.random.choice([mark_c, mark_w], size=num_q, p=[p_correct, 1-p_correct])
            total += outcomes.sum()
    scores.append(total)

scores = np.array(scores)
average_score = scores.mean()
score_min = scores.min()
score_max = scores.max()

# --- Comparative Percentile Modeling Engine ---
def calculate_jee_percentile(target_score):
    """
    Models a standard JEE score distribution curve to calculate an estimated percentile.
    Assumes an average score of 70 and a standard deviation of 45 across 1.4 million takers.
    """
    # Clamping the score to the valid JEE range [-75, 300]
    clamped_score = max(-75, min(300, target_score))
    
    # Generate a normal distribution representing the broader competitive landscape
    np.random.seed(42)  # Fixed seed for stable macro comparison
    broader_population = np.random.normal(loc=70, scale=45, size=100000)
    
    # Calculate the fraction of the population that scored below the targeted average
    count_below = np.sum(broader_population < clamped_score)
    percentile = (count_below / len(broader_population)) * 100
    
    # Cap upper boundary to reflect raw scoring limits
    if clamped_score >= 260:
        percentile = max(percentile, 99.99)
        
    return max(0.01, min(100.0, percentile))

avg_percentile = calculate_jee_percentile(average_score)

print("\n" + "="*40)
print("       MONTE CARLO SIMULATION RESULTS      ")
print("="*40)
print(f"Simulated Average Score  : {average_score:.2f} / 300")
print(f"Statistical Score Range  : [{score_min} to {score_max}]")
print(f"Estimated JEE Percentile : {avg_percentile:.4f} %ile")
print("="*40)

# --- Statistical Curve Plotting ---
plt.figure(figsize=(10, 6))
# Plot histogram of simulated score variants
plt.hist(scores, bins=25, density=True, alpha=0.6, color='#2ca02c', label='Simulated Outcomess')

# Highlight the statistical mean
plt.axvline(average_score, color='red', linestyle='dashed', linewidth=2, 
            label=f'Average Score: {average_score:.1f} ({avg_percentile:.2f}%ile)')

plt.title("Monte Carlo Score Distribution & Strategic Probability Curve")
plt.xlabel("Total Score")
plt.ylabel("Probability Density")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()
