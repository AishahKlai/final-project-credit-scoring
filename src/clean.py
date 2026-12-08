import pandas as pd
from src.paths import RAW

RENAME = {
    "Unnamed: 0": "id",
    "SeriousDlqin2yrs": "default_2y",
    "RevolvingUtilizationOfUnsecuredLines": "revolving_util",
    "age": "age",
    "NumberOfTime30-59DaysPastDueNotWorse": "late_30_59",
    "DebtRatio": "debt_ratio",
    "MonthlyIncome": "monthly_income",
    "NumberOfOpenCreditLinesAndLoans": "open_credit_lines",
    "NumberOfTimes90DaysLate": "late_90",
    "NumberRealEstateLoansOrLines": "real_estate_loans",
    "NumberOfTime60-89DaysPastDueNotWorse": "late_60_89",
    "NumberOfDependents": "dependents",
}

LATE_COLS = ["late_30_59", "late_60_89", "late_90"]


def load_raw():
    """Читает сырой CSV и переименовывает столбцы в snake_case."""
    df = pd.read_csv(RAW / "cs-training.csv")
    return df.rename(columns=RENAME)
