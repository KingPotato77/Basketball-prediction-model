# NBA Game Outcome Prediction Using Machine Learning

This project explores the ability of various machine learning models to predict NBA game results using only preseason statistical data from the previous year. It aims to quantify how accurately future game outcomes can be estimated without in-season information.

## Dataset

- Source: [Kaggle - NBA Database](https://www.kaggle.com/datasets/wyattowalsh/basketball/data)  
- Size: ~13,200 unique games (doubled to 26,400 rows with home/away reversal)
- Features: 38 numerical columns (team statistics i.e. rebounds, field goal percentage, assists, etc.)  
- Target: Binary label indicating the winning team (0 = first team wins, 1 = second team wins)

Example features:
- `fg_pct` — field goal percentage  
- `reb` — rebounds per game  
- `ast` — assists per game  
- `plus_minus` — average point differential per game  

All features are averages from the previous season (except who won each game obviously)

---

##  Methodology

The task is formulated as a supervised binary classification problem. Models were trained using scikit-learn with KFold cross-validation for hyperparameter tuning.

### Models Tested
1. Logistic Regression
   - Tuned parameters: `C`, `solver`
   - Best C = 10, solver = "liblinear"

2. Random Forest
   - Tuned parameters: `max_depth`, `n_estimators`
   - Best: `max_depth = 10`, `n_estimators = 50`

3. Neural Networks
   - Custom 3-layer ReLU + Sigmoid architecture  
   - MLPClassifier from scikit-learn with 1 hidden layer  
   - Tuned parameters: `hidden_layer_sizes`, `activation`, `alpha`

4. XGBoost
   - Tuned parameters: `learning_rate`, `max_depth`, `min_child_weight`
   - Best: `learning_rate = 0.1`, `max_depth = 5`, `min_child_weight = 1`

---

##  Evaluation Metrics

Performance was measured using standard classification metrics:
- Accuracy
- Precision
- Recall
- F1 Score

| Model              | Accuracy | Precision | Recall | F1 Score |
|--------------------|-----------|------------|---------|-----------|
| Logistic Regression | 64.17% | 63.63% | 64.77% | 64.20% |
| Random Forest | 65.64% | 64.28% | 66.83% | 65.53% |
| Simple Neural Net | 64.02% | 62.04% | 78.00% | 69.03% |
| MLP | 63.48% | 64.48% | 61.08% | 62.73% |
| **XGBoost** | **66.38%** | **67.03%** | **65.42%** | **66.12%** |

---

## Key Takeaways

- The XGBoost model achieved the highest accuracy (≈66%).  
- Hyperparameter tuning with KFold cross-validation significantly improved performance across models.  
- Preseason data alone provides limited predictive power due to off-season changes and roster variability.  
- Incorporating in-season or real-time statistics could yield higher accuracies.

---

## Tech Stack

- Python 3
- Pandas — data preprocessing  
- scikit-learn — model training and validation  
- XGBoost — gradient boosting implementation  
- NumPy / Matplotlib — analysis and visualization
