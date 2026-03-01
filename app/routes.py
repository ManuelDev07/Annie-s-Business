from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home():
    return render_template('index.html')

@main_bp.route('/purchases')
def purchases():
    return render_template('purchases.html')

@main_bp.route('/beginning_inventory')
def beginning_inventory():
    return render_template('beginning_inventory.html')

@main_bp.route('/purchase_prices')
def purchase_prices():
    return render_template('purchase_prices.html')

@main_bp.route('/vendor_invoices')
def vendor_invoices():
    return render_template('vendor_invoices.html')

@main_bp.route('/ending_inventory')
def ending_inventory():
    return render_template('ending_inventory.html')

@main_bp.route('/sales')
def sales():
    return render_template('sales.html')
