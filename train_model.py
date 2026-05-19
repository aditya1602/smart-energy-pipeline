import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import joblib

def train_predictive_model():
    print("Loading data from database...")
    
    # 1. Connect to the database and load the data into a Pandas DataFrame
    conn = sqlite3.connect("energy_data.db")
    df = pd.read_sql("SELECT * FROM weather_forecast", conn)
    conn.close()

    # 2. Define Features (X) and Target (y)
    # Features are the inputs we use to make predictions.
    X = df[['temperature_2m', 'cloudcover']]
    # Target is what we want to predict (direct solar radiation).
    y = df['direct_radiation']

    # 3. Split the data
    # We hold back 20% of the data to test how well the model learned.
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Initialize and Train the Model
    print("Training the Linear Regression model...")
    model = LinearRegression()
    
    # This is where the actual math happens. The model finds the best weights.
    model.fit(X_train, y_train)

    # 5. Evaluate the Model
    predictions = model.predict(X_test)
    r2 = r2_score(y_test, predictions)
    
    print("\n--- Model Evaluation ---")
    print(f"R-squared Score: {r2:.2f}") 
    print("(A score closer to 1.0 means the model is highly accurate at explaining the variance.)")

    print("\n--- Model Formula Coefficients ---")
    print(f"Temperature Weight (w1): {model.coef_[0]:.2f}")
    print(f"Cloud Cover Weight (w2): {model.coef_[1]:.2f}")
    print(f"Base Intercept (b): {model.intercept_:.2f}")

    # 6. Save the Model
    # We save this so our UI can instantly load the trained brain tomorrow without retraining.
    model_filename = "solar_model.joblib"
    joblib.dump(model, model_filename)
    print(f"\nSuccess! Model saved to disk as '{model_filename}'")

if __name__ == "__main__":
    train_predictive_model()