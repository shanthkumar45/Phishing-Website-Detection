# train_model.py
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from joblib import dump
from ml_utils import extract_features

def main():
    df = pd.read_csv("dataset.csv")   # you must provide this file

    X = []
    y = []

    for _, row in df.iterrows():
        url = row["url"]
        label = row["label"]  # 0 or 1
        X.append(extract_features(url))
        y.append(label)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
    model.fit(X_train, y_train)

    print("Train accuracy:", model.score(X_train, y_train))
    print("Test accuracy:", model.score(X_test, y_test))

    dump(model, "model.pkl")
    print("Saved model to model.pkl")

if __name__ == "__main__":
    main()
