import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

def train_and_save():
    print("Loading Iris dataset...")
    iris = load_iris()
    X, y = iris.data, iris.target

    print("Training RandomForest model...")
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)

    output_path = "model.joblib"
    joblib.dump(model, output_path)
    print(f"Model successfully saved to {output_path}")

if __name__ == "__main__":
    train_and_save()
