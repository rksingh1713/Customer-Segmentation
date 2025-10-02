from flask import Flask, render_template, request
import pickle
import numpy as np
import os

# Load model and scaler
model = pickle.load(open("customer_segmentation.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if request.method == "POST":
        try:
            # Get form inputs with validation
            gender = int(request.form['gender'])   # Male=0, Female=1
            age = int(request.form['age'])
            income = int(request.form['income'])
            score = int(request.form['score'])

            # Validate input ranges
            if age < 18 or age > 100:
                return render_template("index.html", 
                                     prediction_text="Error: Age must be between 18 and 100")
            if income < 0 or income > 200:
                return render_template("index.html", 
                                     prediction_text="Error: Income must be between 0 and 200k")
            if score < 1 or score > 100:
                return render_template("index.html", 
                                     prediction_text="Error: Spending score must be between 1 and 100")

            # Prepare input
            features = np.array([[gender, age, income, score]])
            features_scaled = scaler.transform(features)

            # Predict cluster
            cluster = model.predict(features_scaled)[0]

            # Enhanced cluster descriptions
            cluster_descriptions = {
                0: "Conservative Spenders - Customers with moderate income and careful spending habits",
                1: "High Value Customers - Customers with high income and high spending score", 
                2: "Budget Conscious - Customers with lower income but strategic spending",
                3: "Potential Customers - Customers with good income but low spending (growth opportunity)",
                4: "Premium Segment - High-value customers with premium spending patterns"
            }

            prediction_text = f"Customer belongs to Cluster {cluster}"
            
            return render_template("index.html", 
                                 prediction_text=prediction_text,
                                 cluster_description=cluster_descriptions.get(cluster, "Unknown segment"))
        
        except ValueError as e:
            return render_template("index.html", 
                                 prediction_text="Error: Please enter valid numeric values")
        except Exception as e:
            return render_template("index.html", 
                                 prediction_text="Error: Something went wrong. Please try again.")
    
    return render_template("index.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
