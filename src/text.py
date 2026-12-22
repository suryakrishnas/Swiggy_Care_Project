import re,string
from sklearn.feature_extraction.text import CountVectorizer,TfidfVectorizer,ENGLISH_STOP_WORDS
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report,confusion_matrix,f1_score
from joblib import dump
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def clean_text(s):
    s=str(s).lower();s=re.sub(r'https?://\S+|www\.\S+',' ',s);s=re.sub(r'@\w+|#\w+',' ',s);s=re.sub(r'ord\d+',' ',s);s=re.sub(r'[^a-z\s]',' ',s);return ' '.join(s.split())
def preprocess(s): return ' '.join(w for w in clean_text(s).split() if w not in ENGLISH_STOP_WORDS)
def train_ticket_model(df):
    texts=df.ticket_text.astype(str).map(preprocess);y=df.category
    Xtr,Xte,ytr,yte=train_test_split(texts,y,test_size=.2,random_state=42,stratify=y)
    vec=TfidfVectorizer(ngram_range=(1,2),min_df=1);A=vec.fit_transform(Xtr);B=vec.transform(Xte);clf=LogisticRegression(max_iter=1500,class_weight='balanced');clf.fit(A,ytr);pred=clf.predict(B)
    dump({'vectorizer':vec,'model':clf},ROOT/'models/ticket_tfidf_v1.pkl')
    return {'macro_f1':float(f1_score(yte,pred,average='macro')),'report':classification_report(yte,pred,output_dict=True),'confusion_matrix':confusion_matrix(yte,pred,labels=clf.classes_).tolist(),'classes':list(clf.classes_),'vocabulary_size':len(vec.vocabulary_),'train_shape':A.shape,'test_shape':B.shape,'sparsity':float(1-A.nnz/(A.shape[0]*A.shape[1]))}
def classify_ticket(text):
    b=__import__('joblib').load(ROOT/'models/ticket_tfidf_v1.pkl');v=b['vectorizer'].transform([preprocess(text)]);p=b['model'].predict_proba(v)[0];i=p.argmax();return {'category':str(b['model'].classes_[i]),'confidence':float(p[i])}
