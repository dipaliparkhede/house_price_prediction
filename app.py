from flask import Flask, request, jsonify
from flask import render_template
from flask_cors import CORS
import pickle
import numpy as np
import pandas as pd
import json


app = Flask(__name__)
CORS(app)

model = pickle.load(open("pune_model.pkl", "rb"))

# Load dataset to populate dropdowns
df = pd.read_csv("Cleaned_Housing_Data.csv")

@app.route("/get_dropdowns", methods=["GET"])
def get_dropdowns():
    area_types = sorted(df['AREA_TYPE'].unique().tolist())
    locations = sorted(df['SITE_LOCATION'].unique().tolist())
    return jsonify({
        "area_types": area_types,
        "locations": locations
    })

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/locations", methods=["GET"])
def locations():
    with open("locations.json") as f:
        return jsonify(json.load(f))



@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        # Fetch sqft value
        sqft_val = data['total_sqft'].strip()
        if '-' in sqft_val:
            low, high = sqft_val.split('-')
            sqft = (float(low) + float(high)) / 2   # take avg
        else:
            sqft = float(sqft_val)

            bhk = int(data['bhk'])
            bath = int(data['bath'])
            balcony = int(data['balcony'])
        area = data['area_type']
        location = data['site_location']

        input_data = pd.DataFrame([[sqft, bhk, bath, balcony, area, location]],
             columns=['TOTAL_SQFT', 'BHK', 'BATH','BALCONY', 'AREA_TYPE', 'SITE_LOCATION'])

        pred = model.predict(input_data)[0]
        return jsonify({'price': float( round(pred, 2))})


    except Exception as e:
        return jsonify({'error': str(e)})


    prediction = model.predict(input_data)[0]
    return jsonify({"Predicted Price (Lakhs)": round(prediction, 2)})


if __name__ == "__main__":
    app.run(debug=True)
