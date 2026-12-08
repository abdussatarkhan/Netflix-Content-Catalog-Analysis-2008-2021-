"""Validation suite for Netflix Content Catalog dataset, EDA script, and dashboard."""

import ast
import os
import pandas as pd

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def test_netflix_dataset_integrity():
    csv_path = os.path.join(REPO_ROOT, "dataset", "Cleaned_Netflix_Dataset.csv")
    assert os.path.isfile(csv_path)
    df = pd.read_csv(csv_path)
    assert len(df) > 5000
    expected_cols = {"type", "rating", "country", "listed_in", "year_added"}
    assert expected_cols.issubset(df.columns)
    assert set(df["type"].dropna().unique()).issubset({"Movie", "TV Show"})


def test_eda_scripts_compile_and_dashboard_valid():
    for rel in ("analysis/netflix_eda.py", "analysis/capture_screenshots.py"):
        fp = os.path.join(REPO_ROOT, rel)
        assert os.path.isfile(fp)
        ast.parse(open(fp, encoding="utf-8", errors="replace").read(), filename=fp)

    html = open(os.path.join(REPO_ROOT, "index.html"), encoding="utf-8", errors="replace").read().lower()
    assert "<html" in html and "</html>" in html
