from app import db
from sqlalchemy import Column, Integer, String, Float


class User(db.Model):
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(200), nullable=False)

# Tables for every CSV file 
class Purchase(db.Model):
    id = Column(Integer, primary_key=True)
    inventory_id = Column(String(255))
    store = Column(Integer)
    brand = Column(String(255), index=True)
    description = Column(String(255))
    size = Column(String(50))
    vendor_number = Column(Integer)
    vendor_name = Column(String(255))
    po_number = Column(Integer)
    po_date = Column(String(50))
    receiving_date = Column(String(50))
    invoice_date = Column(String(50))
    pay_date = Column(String(50))
    purchase_price = Column(Float)
    quantity = Column(Integer)
    dollars = Column(Float)
    classification = Column(Integer)

class Sale(db.Model):
    id = Column(Integer, primary_key=True)
    inventory_id = Column(String(255))
    store = Column(Integer)
    brand = Column(String(255), index=True)
    description = Column(String(255), index=True)
    size = Column(String(50))
    sales_quantity = Column(Integer)
    sales_dollars = Column(Float)
    sales_price = Column(Float)
    sales_date = Column(String(50))
    volume = Column(String(50))
    classification = Column(Integer)
    excise_tax = Column(Float)
    vendor_number = Column(Integer)
    vendor_name = Column(String(255))

class InvoicePurchase(db.Model):
    id = Column(Integer, primary_key=True)
    vendor_number = Column(Integer, index=True)
    vendor_name = Column(String(255))
    invoice_date = Column(String(50))
    po_number = Column(Integer)
    po_date = Column(String(50))
    pay_date = Column(String(50))
    quantity = Column(Integer)
    dollars = Column(Float)
    freight = Column(Float)
    approval = Column(String(255))

class PurchasePrice(db.Model):
    id = Column(Integer, primary_key=True)
    brand = Column(String(255), index=True)
    description = Column(String(255))
    price = Column(Float)
    size = Column(String(50))
    volume = Column(String(50))
    classification = Column(Integer)
    purchase_price = Column(Float)
    vendor_number = Column(Integer)
    vendor_name = Column(String(255))

class BeginningInventory(db.Model):
    id = Column(Integer, primary_key=True)
    inventory_id = Column(String(255), index=True)
    store = Column(Integer)
    city = Column(String(255))
    brand = Column(String(255), index=True)
    description = Column(String(255))
    size = Column(String(50))
    on_hand = Column(Integer)
    price = Column(Float)
    start_date = Column(String(50))

class EndingInventory(db.Model):
    id = Column(Integer, primary_key=True)
    inventory_id = Column(String(255), index=True)
    store = Column(Integer)
    city = Column(String(255))
    brand = Column(String(255), index=True)
    description = Column(String(255))
    size = Column(String(50))
    on_hand = Column(Integer)
    price = Column(Float)
    end_date = Column(String(50))

# Table for Analytics (for reports)
class ProductProfitability(db.Model):
    """
        Pre-calculated table (Data Mart) that stores profitability and margins 
        grouped by product and brand. When consulted, the data will load instantly.
    """
    id = Column(Integer, primary_key=True)
    product_name = Column(String(255), index=True)
    brand_name = Column(String(255), index=True)
    total_revenue = Column(Float)
    total_cost = Column(Float)
    profitability = Column(Float, index=True)
    margin = Column(Float)