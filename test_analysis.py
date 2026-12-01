from pathlib import Path

import pandas as pd

from analysis import 정제


DATA_DIR = Path(__file__).parent
scores_df = pd.read_csv(
    DATA_DIR / "scores_2026.csv",
    encoding="utf-8",
    dtype={"학번": str},
)
mini_df = pd.read_csv(
    DATA_DIR / "mini.csv",
    encoding="utf-8",
    dtype={"학번": str},
)

cleaned_scores_df = 정제(scores_df)
cleaned_mini_df = 정제(mini_df)


def test_scores_2026_has_100_clean_rows():
    assert len(cleaned_scores_df) == 100


def test_cleaned_class_values_are_1반_and_2반():
    assert set(cleaned_scores_df["반"].unique()) == {"1반", "2반"}


def test_grouped_score_sum_matches_total():
    grouped_score_sum = cleaned_scores_df.groupby("반")["점수"].sum().sum()
    assert grouped_score_sum == cleaned_scores_df["점수"].sum()


def test_mini_class_1_average_is_80():
    class_1_average = cleaned_mini_df.loc[
        cleaned_mini_df["반"] == "1반", "점수"
    ].mean()
    assert class_1_average == 80.0