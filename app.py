from fastapi import FastAPI
from pydantic import BaseModel,Field
from typing import Optional
from src.predict import predict_one
from src.text import classify_ticket
from src.agent import run_agent
from src.memory import Memory
app=FastAPI(title='Swiggy Care Copilot',version='1.0.0')
sessions={}
class RiskInput(BaseModel):
    customer_id:str
    order_value:float=Field(ge=0);items_count:int=Field(ge=1);distance_km:float=Field(ge=0)
    promised_delivery_time_min:float=Field(gt=0);actual_delivery_time_min:float=Field(ge=0)
    restaurant_rating:float=Field(ge=1,le=5);customer_age:float=Field(ge=18,le=100)
    membership_tier:str='Basic';city_tier:str='Metro';payment_mode:str='UPI';weather:str='Clear';cuisine:str='Indian';order_date:str='01-01-2025'
class TicketInput(BaseModel):text:str=Field(min_length=1)
class AskInput(BaseModel):message:str=Field(min_length=1);session_id:str='default'
@app.get('/health')
def health():return {'status':'ok','model_version':'v2'}
@app.post('/predict-risk')
def risk(x:RiskInput):return predict_one(x.model_dump())
@app.post('/triage')
def triage(x:TicketInput):return classify_ticket(x.text)
@app.post('/ask')
def ask(x:AskInput):
    s=sessions.setdefault(x.session_id,Memory());r=run_agent(x.message,s);return {'answer':r['answer'],'trace':r['trace']}
