import gradio as gr
import requests

# Your verified Backend URL
BACKEND_URL = "https://mai145-wine-predictor-api.hf.space"

def predict_wine(alcohol, malic_acid, ash, alcalinity, magnesium, phenols, flavanoids, nonflav, proanth, color, hue, od280, proline):
    payload = {
        "alcohol": alcohol,
        "malic_acid": malic_acid,
        "ash": ash,
        "alcalinity_of_ash": alcalinity,
        "magnesium": magnesium,
        "total_phenols": phenols,
        "flavanoids": flavanoids,
        "nonflavanoid_phenols": nonflav,
        "proanthocyanins": proanth,
        "color_intensity": color,
        "hue": hue,
        "od280_od315_of_diluted_wines": od280,
        "proline": proline
    }

    try:
        response = requests.post(f"{BACKEND_URL}/predict", json=payload)
        response.raise_for_status()
        data = response.json()
        return f"Prediction: {data['prediction_name']} (Index: {data['prediction_index']})"
    except Exception as e:
        return f"Error: {str(e)}"

# Define the interface
interface = gr.Interface(
    fn=predict_wine,
    inputs=[
        gr.Number(label="Alcohol", value=13.2),
        gr.Number(label="Malic Acid", value=1.78),
        gr.Number(label="Ash", value=2.14),
        gr.Number(label="Alcalinity of Ash", value=11.2),
        gr.Number(label="Magnesium", value=100),
        gr.Number(label="Total Phenols", value=2.65),
        gr.Number(label="Flavanoids", value=2.76),
        gr.Number(label="Nonflavanoid Phenols", value=0.26),
        gr.Number(label="Proanthocyanins", value=1.28),
        gr.Number(label="Color Intensity", value=4.38),
        gr.Number(label="Hue", value=1.05),
        gr.Number(label="OD280/OD315", value=3.4),
        gr.Number(label="Proline", value=1050),
    ],
    outputs="text",
    title="Wine Variety Predictor",
    description="Enter the chemical properties of the wine to determine its cultivator."
)

if __name__ == "__main__":
    interface.launch()