from flask import Flask, render_template, request

app = Flask(__name__)

# Sample disease data
diseases = {
    "fever": {
        "name": "Fever",
        "description": "A temporary increase in body temperature.",
        "treatment": "Rest, hydration, and paracetamol."
    },
    "diabetes": {
        "name": "Diabetes",
        "description": "A condition that affects blood sugar levels.",
        "treatment": "Insulin therapy, diet control, exercise."
    },
    "flu": {
        "name": "Flu",
        "description": "A viral infection affecting the respiratory system.",
        "treatment": "Rest, fluids, antiviral medications."
    }
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    query = request.form['disease'].lower()

    if query in diseases:
        result = diseases[query]
    else:
        result = {
            "name": "Not Found",
            "description": "No information available.",
            "treatment": "Consult a doctor."
        }

    return render_template('results.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)