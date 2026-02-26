"""
Script to create a trained ML model for crop yield prediction
This will generate crop_model.pkl that the application uses
"""

import pickle
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler

# Create synthetic training data for demonstration
np.random.seed(42)

# Parameters: rainfall, area, soil_n, soil_p, soil_k, soil_ph, crop_type
# Generate realistic agricultural data
n_samples = 500

rainfall = np.random.uniform(400, 1500, n_samples)
area = np.random.uniform(1, 50, n_samples)
soil_n = np.random.uniform(10, 100, n_samples)
soil_p = np.random.uniform(5, 50, n_samples)
soil_k = np.random.uniform(10, 80, n_samples)
soil_ph = np.random.uniform(5.0, 8.5, n_samples)
crop_type = np.random.choice([0, 1, 2], n_samples)  # 0=Wheat, 1=Rice, 2=Maize

# Features
X = np.column_stack([rainfall, area, soil_n, soil_p, soil_k, soil_ph, crop_type])

# Target: Generate realistic yield in tonnes
# Base yield influenced by different factors
base_yield = np.ones(n_samples)
base_yield += rainfall / 500  # More rainfall = more yield (up to a point)
base_yield += soil_n / 50     # More nitrogen = more yield
base_yield += soil_p / 30     # Phosphorus boost
base_yield += soil_k / 40     # Potassium boost
base_yield = base_yield * area  # Area affects total yield

# Add crop-specific variations
for i in range(n_samples):
    if crop_type[i] == 0:  # Wheat
        base_yield[i] *= 1.2
    elif crop_type[i] == 1:  # Rice
        base_yield[i] *= 1.0
    else:  # Maize
        base_yield[i] *= 1.5

# Add some random noise
y = base_yield + np.random.normal(0, base_yield * 0.1, n_samples)
y = np.maximum(y, 0.5)  # Minimum yield

# Create and train model
model = RandomForestRegressor(
    n_estimators=50,
    max_depth=15,
    random_state=42,
    n_jobs=-1
)

model.fit(X, y)

# Save model
model_path = 'ml_model/crop_model.pkl'
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print(f"✓ Model trained successfully!")
print(f"✓ Model saved to: {model_path}")
print(f"✓ Training samples: {n_samples}")
print(f"✓ Model type: RandomForestRegressor")
print(f"\nFeatures used:")
print("  1. Rainfall (mm)")
print("  2. Farm Area (hectares)")
print("  3. Soil Nitrogen (kg/ha)")
print("  4. Soil Phosphorus (kg/ha)")
print("  5. Soil Potassium (kg/ha)")
print("  6. Soil pH")
print("  7. Crop Type (0=Wheat, 1=Rice, 2=Maize)")
print(f"\nMean yield in training data: {y.mean():.2f} tonnes")
print(f"Min yield: {y.min():.2f} tonnes")
print(f"Max yield: {y.max():.2f} tonnes")
