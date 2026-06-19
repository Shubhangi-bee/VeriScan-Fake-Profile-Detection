import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# 1. Load train.csv
df = pd.read_csv("train.csv")

# 2. Rename columns to python-friendly names
df = df.rename(columns={
    "profile pic": "profile_pic",
    "nums/length username": "nums_length_username",
    "fullname words": "fullname_words",
    "nums/length fullname": "nums_length_fullname",
    "name==username": "name_equals_username",
    "description length": "description_length",
    "external URL": "external_url",
    "private": "private",
    "#posts": "posts",
    "#followers": "followers",
    "#follows": "follows",
    "fake": "fake"
})

# 3. Use the first 11 columns as features (X)
feature_columns = [
    "profile_pic",
    "nums_length_username",
    "fullname_words",
    "nums_length_fullname",
    "name_equals_username",
    "description_length",
    "external_url",
    "private",
    "posts",
    "followers",
    "follows"
]
X = df[feature_columns]
y = df["fake"]

# Convert categorical/binary columns if necessary
if X["profile_pic"].dtype == object:
    X["profile_pic"] = X["profile_pic"].map({"Yes": 1, "No": 0})
if X["external_url"].dtype == object:
    X["external_url"] = X["external_url"].map({"Yes": 1, "No": 0})
if X["private"].dtype == object:
    X["private"] = X["private"].map({"Yes": 1, "No": 0})
if X["name_equals_username"].dtype == object:
    X["name_equals_username"] = X["name_equals_username"].astype(int)

# 5. Split data into train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Train a RandomForestClassifier
clf = RandomForestClassifier(random_state=42)
clf.fit(X_train, y_train)

# 7. Print model accuracy
y_pred = clf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model accuracy: {accuracy:.4f}")

# 8. Save the trained model as model.pkl
joblib.dump(clf, "model.pkl")