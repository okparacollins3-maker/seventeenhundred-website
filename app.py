import os
from flask import Flask, render_template

app = Flask(__name__)

products = [
    {'name': 'BLACK TEE v1', 'description': 'Bio-Baumwolle • Limited Run', 'price': 89, 'size': 'XS/S/M/L'},
    {'name': 'ROSE PINK TEE', 'description': 'Signature Colorway • Exclusive', 'price': 95, 'size': 'XS/S/M/L'}
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/products')
def products_route():
    return render_template('products.html', products=products)

@app.route('/models')
def models():
    return render_template('models.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)