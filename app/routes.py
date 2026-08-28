from decimal import Decimal
from flask import Blueprint,request,jsonify
from . import db
from .models import Product,Order,OrderItem
api=Blueprint('api',__name__,url_prefix='/api/v1')

@api.post('/products')
def create_product():
 d=request.get_json() or {}; required=['sku','name','price','stock']
 if any(k not in d for k in required):return jsonify(error='missing fields'),400
 if Product.query.filter_by(sku=d['sku']).first():return jsonify(error='sku exists'),409
 if d['price']<0 or d['stock']<0:return jsonify(error='price/stock must be non-negative'),400
 p=Product(sku=d['sku'],name=d['name'],price=d['price'],stock=d['stock']);db.session.add(p);db.session.commit();return jsonify(id=p.id),201

@api.get('/products')
def products():
 rows=Product.query.filter_by(active=True).order_by(Product.id.desc()).all();return jsonify(items=[serialize_product(p) for p in rows])

@api.post('/products/<int:pid>/stock')
def stock(pid):
 p=db.session.get(Product,pid);d=request.get_json() or {}; delta=d.get('delta')
 if not p:return jsonify(error='not found'),404
 if not isinstance(delta,int) or p.stock+delta<0:return jsonify(error='invalid stock change'),400
 p.stock+=delta;db.session.commit();return jsonify(serialize_product(p))

@api.post('/orders')
def create_order():
 d=request.get_json() or {}; key=request.headers.get('Idempotency-Key'); items=d.get('items',[]);email=d.get('customer_email')
 if not key or not email or not items:return jsonify(error='customer_email, items and Idempotency-Key are required'),400
 old=Order.query.filter_by(idempotency_key=key).first()
 if old:return jsonify(serialize_order(old)),200
 try:
  order=Order(customer_email=email,idempotency_key=key,total=Decimal('0'));db.session.add(order);db.session.flush()
  for item in items:
   p=db.session.get(Product,item.get('product_id'));q=item.get('quantity')
   if not p or not p.active or not isinstance(q,int) or q<=0:raise ValueError('invalid product or quantity')
   available=p.stock-p.reserved
   if available<q:raise ValueError(f'insufficient stock for {p.sku}')
   p.reserved+=q;order.total+=p.price*q;db.session.add(OrderItem(order_id=order.id,product_id=p.id,quantity=q,unit_price=p.price))
  order.status='CONFIRMED';db.session.commit();return jsonify(serialize_order(order)),201
 except ValueError as ex: db.session.rollback();return jsonify(error=str(ex)),409

@api.post('/orders/<int:oid>/ship')
def ship(oid):
 o=db.session.get(Order,oid)
 if not o:return jsonify(error='not found'),404
 if o.status!='CONFIRMED':return jsonify(error='only confirmed orders can ship'),409
 for i in o.items:
  p=db.session.get(Product,i.product_id);p.stock-=i.quantity;p.reserved-=i.quantity
 o.status='SHIPPED';db.session.commit();return jsonify(serialize_order(o))

@api.post('/orders/<int:oid>/cancel')
def cancel(oid):
 o=db.session.get(Order,oid)
 if not o:return jsonify(error='not found'),404
 if o.status not in {'PENDING','CONFIRMED'}:return jsonify(error='order cannot be cancelled'),409
 for i in o.items:db.session.get(Product,i.product_id).reserved-=i.quantity
 o.status='CANCELLED';db.session.commit();return jsonify(serialize_order(o))

@api.get('/orders/<int:oid>')
def get_order(oid):
 o=db.session.get(Order,oid);return (jsonify(serialize_order(o)) if o else (jsonify(error='not found'),404))

def serialize_product(p):return {'id':p.id,'sku':p.sku,'name':p.name,'price':float(p.price),'stock':p.stock,'reserved':p.reserved,'available':p.stock-p.reserved}
def serialize_order(o):return {'id':o.id,'customer_email':o.customer_email,'status':o.status,'total':float(o.total),'items':[{'product_id':i.product_id,'quantity':i.quantity,'unit_price':float(i.unit_price)} for i in o.items]}
