from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
def read_orders(path=ROOT/'data/raw/orders.csv'): return pd.read_csv(path)
def read_tickets(path=ROOT/'data/raw/tickets.csv'): return pd.read_csv(path)
def audit_orders(df):
    return {'shape':df.shape,'dtypes':df.dtypes.astype(str).to_dict(),'missing':df.isna().sum().to_dict(),'duplicates':int(df.duplicated().sum()),'describe':df.select_dtypes('number').describe().to_string()}
def clean_orders(df):
    x=df.drop_duplicates().copy(); x['order_date']=pd.to_datetime(x.order_date,format='%d-%m-%Y',errors='coerce')
    x['restaurant_rating']=x.restaurant_rating.fillna(x.restaurant_rating.median()); x['customer_age']=x.customer_age.fillna(x.customer_age.median())
    x['is_high_value_order']=x.order_value>(x.order_value.quantile(.75)+1.5*(x.order_value.quantile(.75)-x.order_value.quantile(.25)))
    x['delay_min']=(x.actual_delivery_time_min-x.promised_delivery_time_min).clip(lower=0)
    x['delay_ratio']=x.delay_min/x.promised_delivery_time_min.clip(lower=1)
    x['value_per_item']=x.order_value/x.items_count.clip(lower=1)
    x['order_month']=x.order_date.dt.month; x['order_dayofweek']=x.order_date.dt.dayofweek; x['is_weekend']=x.order_dayofweek>=5
    x['distance_band']=pd.cut(x.distance_km,[-1,3,7,12,30],labels=['near','medium','far','very_far']).astype(str)
    x['membership_ordinal']=x.membership_tier.map({'Basic':0,'Silver':1,'Gold':2})
    return x
