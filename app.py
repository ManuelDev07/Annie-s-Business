from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/purchases')
def purchases():
    return render_template('purchases.html')

@app.route('/beginning_inventory')
def beginning_inventory():
    return render_template('beginning_inventory.html')

@app.route('/purchase_prices')
def purchase_prices():
    return render_template('purchase_prices.html')

@app.route('/vendor_invoices')
def vendor_invoices():
    return render_template('vendor_invoices.html')

@app.route('/ending_inventory')
def ending_inventory():
    return render_template('ending_inventory.html')

@app.route('/sales')
def sales():
    return render_template('sales.html')


if __name__ == '__main__':
    app.run(debug=True)
