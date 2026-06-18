from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

#load dataset
data = load_iris()
X = data.data
y = data.target

#split into train (80%) and test (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#scale data for kNN + logistic regression
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 1. LOGISTIC REGRESSION
log_model = LogisticRegression(max_iter=200, solver="liblinear")
log_model.fit(X_train_scaled, y_train)
log_pred = log_model.predict(X_test_scaled)

# 2. K-NEAREST NEIGHBOURS
knn_model = KNeighborsClassifier(n_neighbors=5)
knn_model.fit(X_train_scaled, y_train)
knn_pred = knn_model.predict(X_test_scaled)

# 3. DECISION TREE
tree_model = DecisionTreeClassifier(random_state=42)
tree_model.fit(X_train, y_train)
tree_pred = tree_model.predict(X_test)


models = {
    "Logistic Regression": (log_pred),
    "kNN": (knn_pred),
    "Decision Tree": (tree_pred)
}

for name, predictions in models.items():
    print("\n---", name, "---")
    print("Accuracy:", accuracy_score(y_test, predictions))
    print("Confusion Matrix:\n", confusion_matrix(y_test, predictions))
    print("Classification Report:\n", classification_report(y_test, predictions))
