from pathlib import Path
import re, numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from joblib import dump,load
ROOT=Path(__file__).resolve().parents[1]
def section_chunks(text):
    parts=re.split(r'(?=^## P\d+)',text,flags=re.M);return [{'id':re.search(r'P\d+',p).group(0),'text':p.strip()} for p in parts if re.search(r'P\d+',p)]
def fixed_chunks(text,size=200):return [{'id':f'CH{i:03d}','text':text[i:i+size]} for i in range(0,len(text),size)]
def build_store(chunks):
    docs=[c['text'] for c in chunks];v=TfidfVectorizer(ngram_range=(1,2),stop_words='english');m=v.fit_transform(docs);return {'chunks':chunks,'vectorizer':v,'matrix':m}
def retrieve(query,k=3,store=None):
    if store is None:
        p=ROOT/'models/policy_store.pkl';store=load(p)
    q=store['vectorizer'].transform([query]);scores=cosine_similarity(q,store['matrix'])[0];ix=np.argsort(scores)[::-1][:k]
    return [{'id':store['chunks'][i]['id'],'text':store['chunks'][i]['text'],'score':float(scores[i])} for i in ix]
def initialize():
    text=(ROOT/'data/raw/policies.md').read_text(encoding='utf-8');chunks=section_chunks(text);store=build_store(chunks);dump(store,ROOT/'models/policy_store.pkl');return len(chunks)
