import pandas as pd
CATS=['city_tier','cuisine','payment_mode','weather','distance_band']
def build_features(df):
    x=df.copy()
    for c in ['order_month','order_dayofweek','is_weekend','delay_min','delay_ratio','value_per_item','membership_ordinal']:
        if c not in x: raise ValueError(f'Missing engineered field: {c}; run clean_orders first')
    x=pd.get_dummies(x,columns=CATS,drop_first=False,dtype=int)
    return x
