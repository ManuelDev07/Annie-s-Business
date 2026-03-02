from app import db
from app.models import Sale, PurchasePrice, ProductProfitability
from flask import Blueprint, render_template
from sqlalchemy import func, desc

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
    # Products with highest profitability and margin
    top_sales_products = ProductProfitability.query.filter(
        ProductProfitability.profitability > 0
    ).order_by(
        ProductProfitability.profitability.desc()
    ).limit(10).all()

    top_products = [
        {
            'name': product.product_name,
            'profitability': round(product.profitability, 2),
            'margin': round(product.margin, 2)
        } for product in top_sales_products
    ]

    # Brands with highest profitability and margin
    top_sales_brands = db.session.query(
        ProductProfitability.brand_name.label('brand'),
        func.sum(ProductProfitability.total_revenue).label('total_revenue'),
        func.sum(ProductProfitability.total_cost).label('total_cost'),
        func.sum(ProductProfitability.profitability).label('profitability')
    ).group_by(
        ProductProfitability.brand_name
    ).having(
        func.sum(ProductProfitability.profitability) > 0
    ).order_by(
        desc(func.sum(ProductProfitability.profitability))
    ).limit(10).all()

    top_brands = [
        {
            'name': brand.brand,
            'profitability': round(brand.profitability, 2),
            'margin': round(((brand.total_revenue - brand.total_cost) / brand.total_revenue) * 100, 2) if brand.total_revenue > 0 else 0
        } for brand in top_sales_brands
    ]

    # Products with lowest profitability
    lowest_sales_products = ProductProfitability.query.filter(
        ProductProfitability.profitability <= 0
    ).order_by(
        ProductProfitability.profitability.asc()
    ).limit(50).all()

    lowest_sales_products = [
        {
            'product': product.product_name,
            'brand': product.brand_name,
            'profitability': round(product.profitability, 2),
            'margin': round(product.margin, 2)
        } for product in lowest_sales_products
    ]

    return render_template('sales.html', top_products=top_products, top_brands=top_brands, loss_products=lowest_sales_products)
