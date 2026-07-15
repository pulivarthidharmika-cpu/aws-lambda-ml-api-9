import json
import joblib
import os
import numpy as np

# Load the trained model
MODEL_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "model", "model.pkl")
)

model = joblib.load(MODEL_PATH)

def lambda_handler(event, context):
    try:
        # Read JSON body
        if "body" in event:
            data = json.loads(event["body"])
        else:
            data = event

        features = [
            data["alcohol"],
            data["malic_acid"],
            data["ash"],
            data["alcalinity_of_ash"],
            data["magnesium"],
            data["total_phenols"],
            data["flavanoids"],
            data["nonflavanoid_phenols"],
            data["proanthocyanins"],
            data["color_intensity"],
            data["hue"],
            data["od280_od315"],
            data["proline"]
        ]

        prediction = model.predict(np.array(features).reshape(1, -1))[0]

        return {
            "statusCode": 200,
            "body": json.dumps({
                "prediction": int(prediction)
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }