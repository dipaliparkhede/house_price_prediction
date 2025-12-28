import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
import pickle

# Load dataset
df = pd.read_csv("Pune_120_Locations_30000.csv")
df.columns = df.columns.str.upper()

def convert_sqft(x):
    try:
        if isinstance(x, str):
            if '-' in x:
                low, high = x.split('-')
                return (float(low) + float(high)) / 2
            return float(x)
        return float(x)
    except:
        return None

df['TOTAL_SQFT'] = df['TOTAL_SQFT'].apply(convert_sqft)

# Feature engineering
df['BHK'] = df['SIZE'].str.extract(r'(\d+)').astype(int)

X = df[['TOTAL_SQFT', 'BATH', 'BALCONY', 'SITE_LOCATION', 'AREA_TYPE', 'BHK']]
y = df['PRICE']


categorical_cols = ['SITE_LOCATION', 'AREA_TYPE']
numerical_cols = ['TOTAL_SQFT', 'BATH', 'BALCONY', 'BHK']

preprocess = ColumnTransformer([
    ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_cols)
], remainder='passthrough')

model = Pipeline([
    ('preprocessor', preprocess),
    ('regressor', RandomForestRegressor())
])

# Split + Train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("pune_model.pkl", "wb"))

print("🎯 Model Training Completed Successfully 🚀")
