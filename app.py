from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/add-product')
def add_product():
    return render_template('add-product.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/product_detail')
def product_detail():
    return render_template('product_detail.html')


@app.route('/products')
def products():
    return render_template('products.html')



if __name__ == '__main__':
    app.run(debug=True)