import os
import json
import re
import joblib
from flask import Flask, render_template, request, jsonify

app = Flask(__name__, static_folder='static', template_folder='templates')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'svm_steam_pipeline.joblib')
METRICS_PATH = os.path.join(BASE_DIR, 'models', 'metrics.json')

model = joblib.load(MODEL_PATH)
with open(METRICS_PATH, 'r', encoding='utf-8') as f:
    METRICS = json.load(f)

ENGLISH_STOPWORDS = set([
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours",
    "he", "him", "his", "she", "her", "it", "its", "they", "them", "their", "what", "which",
    "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", "were", "be",
    "been", "being", "have", "has", "had", "do", "does", "did", "a", "an", "the", "and", "but",
    "if", "or", "because", "as", "until", "while", "of", "at", "by", "for", "with", "about",
    "against", "between", "into", "through", "during", "before", "after", "above", "below",
    "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again", "further",
    "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both", "each",
    "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same",
    "so", "than", "too", "very", "s", "t", "can", "will", "just", "should", "now", "even", "get"
])

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    tokens = [w for w in text.split() if w not in ENGLISH_STOPWORDS and len(w) > 2]
    return " ".join(tokens)

@app.route('/')
def index():
    return render_template('index.html', metrics=METRICS)

@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.get_json(silent=True) or {}
    raw_text = data.get('text', '').strip()
    if not raw_text:
        return jsonify({'error': 'Masukkan teks ulasan game terlebih dahulu.'}), 400

    cleaned = clean_text(raw_text)
    pred_label = model.predict([cleaned])[0]
    probs = model.predict_proba([cleaned])[0]
    classes = list(model.classes_)
    prob_dict = {cls: round(float(p) * 100, 2) for cls, p in zip(classes, probs)}

    return jsonify({
        'raw_text': raw_text,
        'cleaned_text': cleaned,
        'prediction': pred_label,
        'probabilities': prob_dict,
        'confidence': max(prob_dict.values())
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
