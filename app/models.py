from datetime import datetime
from . import db

class Product(db.Model):
    id=db.Column(db.Integer,primary_key=True); sku=db.Column(db.String(50),unique=True,nullable=False); name=db.Column(db.String(160),nullable=False); price=db.Column(db.Numeric(12,2),nullable=False); active=db.Column(db.Boolean,default=True,nullable=False); stock=db.Column(db.Integer,default=0,nullable=False); reserved=db.Column(db.Integer,default=0,nullable=False); created_at=db.Column(db.DateTime,default=datetime.utcnow,nullable=False)

class Order(db.Model):
    id=db.Column(db.Integer,primary_key=True); customer_email=db.Column(db.String(150),nullable=False); status=db.Column(db.String(30),default='PENDING',nullable=False); total=db.Column(db.Numeric(12,2),default=0,nullable=False); idempotency_key=db.Column(db.String(120),unique=True,nullable=False); created_at=db.Column(db.DateTime,default=datetime.utcnow,nullable=False); items=db.relationship('OrderItem',backref='order',cascade='all, delete-orphan')

class OrderItem(db.Model):
    id=db.Column(db.Integer,primary_key=True); order_id=db.Column(db.Integer,db.ForeignKey('order.id'),nullable=False); product_id=db.Column(db.Integer,db.ForeignKey('product.id'),nullable=False); quantity=db.Column(db.Integer,nullable=False); unit_price=db.Column(db.Numeric(12,2),nullable=False)
