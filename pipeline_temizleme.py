import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, FunctionTransformer

# 1. Function: Clip outliers using IQR limits
def clip_outliers(X):
    df_temp = pd.DataFrame(X).copy()
    for col in df_temp.columns:
        q1 = df_temp[col].quantile(0.25)
        q3 = df_temp[col].quantile(0.75)
        iqr = q3 - q1
        df_temp[col] = np.clip(df_temp[col], q1 - 1.5 * iqr, q3 + 1.5 * iqr)
    return df_temp.values

# 2. Function: Build preprocessing pipeline
def build_pipeline(num_cols, cat_cols):
    num_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("outlier", FunctionTransformer(clip_outliers, feature_names_out="one-to-one")),
        ("scaler", StandardScaler())
    ])
    cat_pipe = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
    ])
    return ColumnTransformer([
        ("num", num_pipe, num_cols),
        ("cat", cat_pipe, cat_cols)
    ])

if __name__ == "__main__":
    # Load OpenML Titanic dataset
    raw = fetch_openml("titanic", version=1, as_frame=True).frame
    df = raw[["pclass", "sex", "age", "fare", "embarked"]].copy()
    df[["pclass", "age", "fare"]] = df[["pclass", "age", "fare"]].astype(float)

    train_df, new_df = train_test_split(df, test_size=0.2, random_state=42)
    num_cols = ["pclass", "age", "fare"]
    cat_cols = ["sex", "embarked"]

    pipe = build_pipeline(num_cols, cat_cols)
    clean_train = pipe.fit_transform(train_df)
    clean_new = pipe.transform(new_df)  # Bonus: apply to new data

    clean_df = pd.DataFrame(clean_train, columns=pipe.get_feature_names_out())
    clean_df.to_csv("outputs/cleaned_data.csv", index=False)

    report = (
        f"# Before / After Report\n"
        f"- Train Rows: {len(train_df)} -> Cleaned Rows: {len(clean_df)}\n"
        f"- Bonus New Data Rows: {len(clean_new)}\n"
        f"- Missing Values: {int(train_df.isnull().sum().sum())} -> {int(clean_df.isnull().sum().sum())}\n"
        f"- Columns: {train_df.shape[1]} -> {clean_df.shape[1]}\n"
    )
    with open("outputs/before_after_report.md", "w", encoding="utf-8") as f:
        f.write(report)

    plt.figure(figsize=(6, 4))
    train_df["fare"].dropna().hist(bins=30, color="salmon", edgecolor="black")
    plt.title("Before Cleaning: Fare Distribution")
    plt.tight_layout()
    plt.savefig("outputs/plot1_before_fare.png")
    plt.close()

    plt.figure(figsize=(6, 4))
    clean_df["num__fare"].hist(bins=30, color="skyblue", edgecolor="black")
    plt.title("After Cleaning: Scaled Fare Distribution")
    plt.tight_layout()
    plt.savefig("outputs/plot2_after_fare.png")
    plt.close()

    print("Done! Outputs saved to outputs/ folder.")