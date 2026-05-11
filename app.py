from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    try:
        # Get input
        feature = request.form.get('feature')

        # Convert to float
        feature = float(feature)

        # Prediction
        prediction = model.predict([[feature]])

        if prediction[0] == 1:
            result = "cancrous"
        else:
            result = "safe"

        return render_template('index.html', message=result)

    except ValueError:
        return render_template(
            'index.html',
            message="Please enter a valid numeric value"
        )


if __name__ == "__main__":
    app.run(debug=True)