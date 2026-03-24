from flask import Flask, render_template, request

app = Flask(__name__)

# Simple logic (demo ke liye)
def check_news(text):
    fake_words = ["fake", "rumor", "not true", "viral"]
    for word in fake_words:
        if word in text.lower():
            return "Fake News ❌"
    return "Real News ✅"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    news = request.form['news']
    result = check_news(news)
    return render_template('index.html', prediction_text=result)

if __name__ == "__main__":
    app.run()