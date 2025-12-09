from flask import Flask, request, jsonify
import joblib
import numpy as np

# Skapa Flask-app
app = Flask(__name__)

# Ladda den tränade modellen
model = joblib.load("automobile_mpg_model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        # Hämta JSON-data och gör om till numpy-array
        features = np.array([
            data["cylinders"],
            data["displacement"],
            data["horsepower"],
            data["weight"],
            data["acceleration"],
            data["model_year"]
        ]).reshape(1, -1)

        # Modellens prediktion
        prediction = model.predict(features)

        # Returnera som JSON
        return jsonify({
            "predicted_mpg": float(prediction[0])
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == "__main__":
    app.run(debug=True)
