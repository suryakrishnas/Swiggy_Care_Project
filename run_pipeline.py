from pathlib import Path
import json,sys
from src.generate_data import main as generate
from src.data import read_orders,read_tickets,clean_orders,audit_orders
from src.features import build_features
from src.segments import segment_customers
from src.train import run_training
from src.text import train_ticket_model
from src.rag import initialize
ROOT=Path(__file__).resolve().parent
for p in ['data/processed','models','docs']: (ROOT/p).mkdir(exist_ok=True)
generate(); raw=read_orders(); tickets=read_tickets(); audit=audit_orders(raw)
clean=clean_orders(raw);clean.to_csv(ROOT/'data/processed/orders_clean.csv',index=False)
feat=build_features(clean);feat.to_csv(ROOT/'data/processed/orders_features.csv',index=False)
seg,scores=segment_customers(clean); modeldata=feat.merge(seg[['customer_id','segment_name']],on='customer_id',how='left');modeldata.to_csv(ROOT/'data/processed/orders_model.csv',index=False)
# segment labels encoded for model pipeline
modeldata['segment_code']=modeldata.segment_name.astype('category').cat.codes;modeldata=modeldata.drop(columns=['segment_name'])
mod=run_training(modeldata);txt=train_ticket_model(tickets);rag_n=initialize()
(ROOT/'docs/data_audit.md').write_text('# Data audit\n\n'+json.dumps(audit,indent=2,default=str)+'\n',encoding='utf-8')
(ROOT/'docs/modelling_report.md').write_text('# Modelling report\n\n```json\n'+json.dumps({'segmentation':scores,'refund_model':mod},indent=2)+'\n```\n',encoding='utf-8')
(ROOT/'docs/text_report.md').write_text('# Ticket text report\n\n```json\n'+json.dumps(txt,indent=2)+'\n```\n',encoding='utf-8')
(ROOT/'docs/eda_findings.md').write_text('# EDA findings\n\n'+clean[['order_value','distance_km','actual_delivery_time_min','restaurant_rating']].describe().to_markdown()+'\n',encoding='utf-8')
(ROOT/'docs/rag_report.md').write_text(f'# RAG report\n\nSection chunk count: {rag_n}. The store uses local TF-IDF retrieval in this lightweight implementation.\n',encoding='utf-8')
(ROOT/'docs/agent_report.md').write_text('# Agent report\n\nThe agent validates order references, invokes order and compensation/risk tools, and falls back to policy retrieval.\n',encoding='utf-8')
print('Pipeline complete. Review docs/*.md and models/.')
