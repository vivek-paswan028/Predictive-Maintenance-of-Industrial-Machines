# Predictive Maintenance of Industrial Devices

Project notebooks and dataset for experimenting with predictive maintenance models (XGBoost, gradient boosting, etc.).

Contents
- `gbc.ipynb` — Notebook exploring gradient boosting classifier experiments.
- `xgb.ipynb` — Notebook with XGBoost experiments and model training.
- `predictive_maintenance.csv` — Dataset used by the notebooks.

Prerequisites
- Python 3.8+ (recommended)
- Create a virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Running the notebooks
- Start Jupyter and open the notebooks in a browser:

```bash
jupyter notebook
# then open gbc.ipynb or xgb.ipynb
```

Dataset
- `predictive_maintenance.csv` contains the features and labels used to train and evaluate models. Ensure it is in the repository root when running the notebooks.

Notes
- The notebooks perform data preprocessing, feature engineering, model training, evaluation, and basic visualization. Inspect the notebooks for experiment parameters and results.
- If you want reproducible runs, set random seeds inside the notebooks and persist trained models using `joblib` or similar.

Future work / Suggestions
- Add a `data/` folder and data-loading utilities.
- Add a `scripts/` folder for preprocessing and training CLI scripts.
- Add unit tests and a small example script to run evaluation outside notebooks.

Contact
- For questions, modify or extend the notebooks and open an issue or contact the project owner.
