from flask import Flask, render_template, request, redirect, url_for
import json, os

app = Flask(__name__)
DATA_FILE = 'data.json'

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

@app.route('/')
def index():
    data = load_data()
    q = request.args.get('q', '').lower()
    if q:
        data = [d for d in data if q in d.get('description', '').lower()]
    return render_template('index.html', data=data, q=q)

@app.route('/new', methods=['POST'])
def new():
    data = load_data()
    entry = {key: request.form.get(key, '') for key in [
        'date','description','wall','capacity','qty','price','subtotal',
        'total','boxes','pallets','transport','notes'
    ]}
    data.append(entry)
    save_data(data)
    return redirect(url_for('index'))

@app.route('/health')
def health():
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
