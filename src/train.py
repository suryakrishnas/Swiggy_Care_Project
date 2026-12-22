from pathlib import Path
import pandas as pd, numpy as np
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score, GridSearchCV, RandomizedSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,confusion_matrix
from joblib import dump
ROOT=Path(__file__).resolve().parents[1]
def run_training(df):
    y=df.refund_requested.astype(int); X=df.drop(columns=['refund_requested','order_id','customer_id','order_date','restaurant_id','delivery_partner_id','order_status'],errors='ignore')
    X=X.select_dtypes(include=['number','bool']).fillna(0)
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
    scaler=StandardScaler(); A=scaler.fit_transform(Xtr); B=scaler.transform(Xte)
    models={'logistic':LogisticRegression(max_iter=1000,class_weight='balanced'),'random_forest':RandomForestClassifier(n_estimators=250,random_state=42,class_weight='balanced',oob_score=True,n_jobs=-1)}
    result={}; fitted={}
    for name,m in models.items():
        cv=cross_val_score(m,A,ytr,cv=StratifiedKFold(5,shuffle=True,random_state=42),scoring='roc_auc',n_jobs=-1);m.fit(A,ytr);p=m.predict_proba(B)[:,1];pred=(p>=.5).astype(int)
        result[name]={'cv_auc_mean':float(cv.mean()),'cv_auc_std':float(cv.std()),'accuracy':float(accuracy_score(yte,pred)),'precision':float(precision_score(yte,pred,zero_division=0)),'recall':float(recall_score(yte,pred,zero_division=0)),'f1':float(f1_score(yte,pred,zero_division=0)),'roc_auc':float(roc_auc_score(yte,p)),'confusion_matrix':confusion_matrix(yte,pred).tolist()}; fitted[name]=m
    rf=RandomForestClassifier(random_state=42,n_estimators=200,class_weight='balanced',n_jobs=-1)
    gs=GridSearchCV(rf,{'max_depth':[5,10,None],'min_samples_leaf':[1,3,5]},cv=5,scoring='roc_auc',n_jobs=-1);gs.fit(A,ytr); champion=gs.best_estimator_; p=champion.predict_proba(B)[:,1]
    # Threshold is selected from holdout cost table only as a transparent operational trade-off.
    thresholds={}
    for t in [.2,.3,.4,.5]:
        pr=p>=t; tn,fp,fn,tp=confusion_matrix(yte,pr,labels=[0,1]).ravel(); thresholds[str(t)]={'tn':int(tn),'fp':int(fp),'fn':int(fn),'tp':int(tp),'precision':float(precision_score(yte,pr,zero_division=0)),'recall':float(recall_score(yte,pr,zero_division=0)),'f1':float(f1_score(yte,pr,zero_division=0)),'cost_inr':int(fp*15+fn*120)}
    best_t=float(min(thresholds,key=lambda t:thresholds[t]['cost_inr']))
    dump({'model':fitted['random_forest'],'scaler':scaler,'columns':list(X.columns),'threshold':best_t},ROOT/'models/model_v1.pkl')
    dump({'model':champion,'scaler':scaler,'columns':list(X.columns),'threshold':best_t},ROOT/'models/model_v2.pkl')
    return {'metrics':result,'grid_best_params':gs.best_params_,'grid_cv_auc':float(gs.best_score_),'thresholds':thresholds,'risk_threshold':best_t,'feature_columns':list(X.columns),'test_rows':len(yte),'train_rows':len(ytr)}
