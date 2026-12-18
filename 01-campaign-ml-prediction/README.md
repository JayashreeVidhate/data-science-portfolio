# Campaign Performance Prediction

Predicts marketing campaign performance (revenue / conversions) from campaign metadata using ML models, with feature engineering and hyperparameter tuning.

## Tech Stack
- Python, Pandas, NumPy
- Scikit-learn (Random Forest, Ridge, Linear Regression, Decision Trees)
- XGBoost
- Matplotlib for evaluation plots

## Features Used
Channel, creative type, budget, duration, day of week, seasonality flags, target audience segment.

## Techniques
- Feature engineering (one-hot encoding, cyclical date encoding)
- Grid Search + 5-fold Cross-Validation
- Recursive Feature Elimination (RFE)
- Model comparison on RMSE and R²

## How to Run
```bash
pip install -r ../requirements.txt
jupyter notebook notebooks/campaign_prediction.ipynb
```

Or run as a script:
```bash
python python/train_model.py
```
