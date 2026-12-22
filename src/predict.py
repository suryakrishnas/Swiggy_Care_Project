from pathlib import Path
import pandas as pd, numpy as np
from joblib import load
ROOT=Path(__file__).resolve().parents[1]
RISK_THRESHOLD=.3
def load_model(version='v2'): return load(ROOT/f'models/model_{version}.pkl')
def _features(order_dict, bundle):
    d=pd.DataFrame([order_dict]); d['delay_min']=(d.get('actual_delivery_time_min',0)-d.get('promised_delivery_time_min',0)).clip(lower=0); d['delay_ratio']=d.delay_min/d.get('promised_delivery_time_min',pd.Series([1])).clip(lower=1); d['value_per_item']=d.get('order_value',0)/d.get('items_count',pd.Series([1])).clip(lower=1)
    d['order_month']=pd.to_datetime(d.get('order_date',pd.Series(['01-01-2025'])),dayfirst=True,errors='coerce').dt.month.fillna(1);d['order_dayofweek']=pd.to_datetime(d.get('order_date',pd.Series(['01-01-2025'])),dayfirst=True,errors='coerce').dt.dayofweek.fillna(0);d['is_weekend']=d.order_dayofweek>=5
    d['membership_ordinal']=d.get('membership_tier','Basic').map({'Basic':0,'Silver':1,'Gold':2}) if hasattr(d.get('membership_tier','Basic'),'map') else 0
    d['distance_band']=pd.cut(d.get('distance_km',pd.Series([0])),[-1,3,7,12,30],labels=['near','medium','far','very_far']).astype(str)
    d=pd.get_dummies(d,columns=['city_tier','cuisine','payment_mode','weather','distance_band'],dtype=int)
    X=d.select_dtypes(include=['number','bool']).reindex(columns=bundle['columns'],fill_value=0).fillna(0)
    return bundle['scaler'].transform(X)
def predict_one(order_dict,version='v2'):
    b=load_model(version); x=_features(order_dict,b); p=float(b['model'].predict_proba(x)[0,1]); t=float(b.get('threshold',RISK_THRESHOLD));return {'refund_risk_probability':p,'risk_threshold':t,'is_high_risk':bool(p>=t)}
def predict_batch(input_csv,output_csv,version='v2'):
    df=pd.read_csv(input_csv); out=[]
    for row in df.to_dict('records'): out.append(predict_one(row,version))
    result=pd.concat([df,pd.DataFrame(out)],axis=1);result.to_csv(output_csv,index=False);return result
