import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
data = pd.read_csv('urban_heat.csv')

# Features
X = data[['humidity', 'traffic', 'vegetation', 'building_density']]

# Target
y = data['temperature']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, 'model.pkl')

print('Model trained successfully!')