# JEE Score Modelling & Strategic Probability Engine (Monte Carlo)

## Project Origin & Personal Context
I built this script during my Class 12 preparation while actively studying for the Joint Entrance Examination (JEE). When attempting full-length mock papers, I often found myself over-thinking ambiguous questions and hesitating to take calculated risks on choices where I had successfully eliminated one or two options. 

To overcome this psychological block, I engineered this simulator. By mapping out the exact laws of probability and running thousands of randomized trials, I proved to myself mathematically that sitting on questions where I had structural leverage actually dragged down my macro score. This script served as my personal strategic validation to stay aggressive, attempt more questions confidently, and maximize my percentile.

---

## Technical Architecture
This repository contains a localized data science framework written in Python that replaces emotional guesswork with raw statistical modeling. It runs high-volume stochastic trials (Monte Carlo simulations) to map out every single potential variation of an exam score based on a candidate's variable confidence levels across different question categories.

### Mathematical Framework
The script evaluates the standard Indian competitive exam marking scheme structure ($+4$ marks for a correct match, $-1$ mark for an incorrect penalty) across four distinct probability tiers:
1. **Definite Tier:** Questions with $100\%$ structural certainty ($p = 1.0$).
2. **Eliminated-2 Tier:** Questions where two options are filtered out ($p = 0.50$).
3. **Eliminated-1 Tier:** Questions where one option is filtered out ($p = 0.33$).
4. **Pure Guess Tier:** Complete statistical ambiguity across all four options ($p = 0.25$).

The cumulative distribution of outcomes models the overall expected value ($E$) for the random variable score ($X$):

$$E[X] = \sum_{i} n_i \cdot \left[ 4p_i - 1(1 - p_i) \right]$$

---

## Features & Implementation Highlights
* **Stochastic Vector Sampling:** Utilizes `np.random.choice` array generation to simulate 5,000 distinct parallel exam-taking outcomes simultaneously within fractions of a second.
* **Macro Percentile Modeling:** Features a static population engine (`np.random.normal`) that projects the user's simulated average score onto a normal distribution curves mimicking $1.4\text{ million}$ national test-takers to compute an estimated percentile threshold.
* **Data Visualization:** Deploys `matplotlib.pyplot.hist` to generate a probability density histogram, displaying the variance, statistical spread, and expected scoring mean clearly.

---

## Getting Started

### Prerequisites
Make sure you have the core Python data science packages installed:
```bash
pip install numpy matplotlib
```

### Running the Simulator
Run the script through your terminal and enter your active mock paper parameters when prompted:
```bash
python jee_monte_carlo.py
```
