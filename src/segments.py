import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from pathlib import Path
from joblib import dump
ROOT=Path(__file__).resolve().parents[1]
def segment_customers(orders):
    c=orders.groupby('customer_id').agg(orders_last_90d=('order_id','count'),avg_order_value_inr=('order_value','mean'),customer_tenure_days=('customer_tenure_days','max')).reset_index()
    sc=StandardScaler(); z=sc.fit_transform(c.iloc[:,1:]); scores={}
    for k in range(2,7):
        km=KMeans(n_clusters=k,random_state=42,n_init=10).fit(z); scores[k]={'inertia':float(km.inertia_),'silhouette':float(silhouette_score(z,km.labels_))}
    k=max(scores,key=lambda a:scores[a]['silhouette']); km=KMeans(n_clusters=k,random_state=42,n_init=10).fit(z); c['segment']=km.labels_
    names={i:f'Segment {i+1}' for i in range(k)}; c['segment_name']=c.segment.map(names)
    dump({'scaler':sc,'kmeans':km},ROOT/'models/segmenter.pkl'); c.to_csv(ROOT/'data/processed/customer_segments.csv',index=False)
    return c,scores
