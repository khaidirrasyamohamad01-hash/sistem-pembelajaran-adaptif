import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# 1. Baca dataset
df = pd.read_csv("data/dataset_simulasi.csv")

# 2. Pisahkan fitur dan label
X = df[["nilai_pretest", "persen_materi", "percobaan_kuis", "nilai_kuis"]]
y = df["tingkat_penguasaan"]

# 3. Split train/test (80:20)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Latih Decision Tree
model = DecisionTreeClassifier(max_depth=5, random_state=42)
model.fit(X_train, y_train)

# 5. Evaluasi
y_pred = model.predict(X_test)
print("Accuracy :", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred, average="weighted"))
print("Recall   :", recall_score(y_test, y_pred, average="weighted"))
print("F1-score :", f1_score(y_test, y_pred, average="weighted"))

# 6. Simpan model
joblib.dump(model, "model/model.pkl")
print("Model disimpan ke model/model.pkl")