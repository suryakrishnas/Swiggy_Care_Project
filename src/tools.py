from pathlib import Path
import re,pandas as pd
from src.rag import retrieve
from src.predict import predict_one
ROOT=Path(__file__).resolve().parents[1]
def _orders():return pd.read_csv(ROOT/'data/processed/orders_clean.csv')
def get_order_details(order_id):
    """Look up one order. IDs must match ORD plus six digits."""
    if not re.fullmatch(r'ORD\d{6}',str(order_id)):return {'error':'Malformed order ID.'}
    df=_orders();r=df[df.order_id==order_id]
    if r.empty:return {'error':'Order not found.'}
    return r.iloc[0].to_dict()
def check_delay_compensation(order_id):
    """Apply P01 compensation tiers after validating order details."""
    d=get_order_details(order_id)
    if 'error' in d:return d
    delay=float(d['delay_min']);amount=100 if delay>=60 else 50 if delay>=30 else 0
    return {'order_id':order_id,'delay_min':delay,'compensation_inr':amount,'policy_id':'P01'}
def predict_refund_risk(order_id):
    d=get_order_details(order_id)
    if 'error' in d:return d
    return {'order_id':order_id,**predict_one(d)}
def search_policy(query):return retrieve(query,k=3)
