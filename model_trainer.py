import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import pickle

def train_model():
    print("Loading data...")
    try:
        df = pd.read_csv("student_data.csv")
    except FileNotFoundError:
        print("Error: student_data.csv not found. Please run data_generator.py first.")
        return

    # Define features and target
    X = df.drop('Performance_Category', axis=1)
    y = df['Performance_Category']

    print("Splitting and scaling data...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train_scaled, y_train)
    
    accuracy = model.score(X_test_scaled, y_test)
    print(f"Model trained successfully. Accuracy on test set: {accuracy * 100:.2f}%")

    # Save model and scaler
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
        
    with open('scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
        
    print("Model and scaler saved to model.pkl and scaler.pkl")

if __name__ == "__main__":
    train_model()
