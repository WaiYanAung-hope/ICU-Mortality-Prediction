import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------
# LOAD DATASET
# -----------------------------
data = pd.read_excel("dataset/icu_mortality.xlsx")

# -----------------------------
# FIX AGE COLUMN (range → number)
# -----------------------------
age_map = {
    "0-60": 30,
    "60-80": 70,
    ">80": 85
}

data["Age"] = data["Age"].map(age_map)

# -----------------------------
# TARGET VARIABLE
# -----------------------------
y = data["Death"]

# -----------------------------
# FEATURES
# -----------------------------
X = data.drop(columns=["Death", "Derivation cohort"])

# -----------------------------
# ENCODE CATEGORICAL COLUMNS
# -----------------------------
encoder = LabelEncoder()
for col in X.columns:
    if X[col].dtype == "object":
        X[col] = encoder.fit_transform(X[col])

# -----------------------------
# HANDLE MISSING VALUES
# -----------------------------
X = X.fillna(X.median(numeric_only=True))

# -----------------------------
# TRAIN-TEST SPLIT
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -----------------------------
# TRAIN MODEL
# -----------------------------
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
model.fit(X_train, y_train)

# -----------------------------
# PREDICTION & EVALUATION
# -----------------------------
y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))
