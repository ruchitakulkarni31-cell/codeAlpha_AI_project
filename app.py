from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ""
    if request.method == 'POST':
        text = request.form['text']
        lang = request.form['lang']

        translated = GoogleTranslator(source='auto', target=lang).translate(text)
        result = translated

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)