import re
from src.memory import Memory
from src.tools import get_order_details,check_delay_compensation,predict_refund_risk,search_policy
from src.text import classify_ticket
from src.llm import build_prompt,mock_llm

def run_agent(message,session=None):
    session=session or Memory();trace=[];order=re.search(r'ORD\d{6}',message,re.I);oid=order.group(0).upper() if order else None
    if not oid and re.search(r'compensation|late|delay',message,re.I): oid=session.key_facts.get('last_order_id')
    category=classify_ticket(message)['category'] if __import__('pathlib').Path('models/ticket_tfidf_v1.pkl').exists() else 'unknown'
    if re.search(r'ORD\d{1,5}(?!\d)',message,re.I):
        answer='Please provide a valid six-digit order reference (ORD followed by six digits).';session.add(message,answer);return {'answer':answer,'trace':trace,'session':session}
    hits=[]
    if not oid and re.search(r'(who am i|my name|which order|order id|where am i from)',message,re.I):
        facts=session.key_facts
        parts=[]
        if facts.get('name'): parts.append(f"Your name is {facts.get('name')}.")
        if facts.get('city'): parts.append(f"You said you are from {facts.get('city')}.")
        if facts.get('last_order_id'): parts.append(f"Your last referenced order is {facts.get('last_order_id')}.")
        answer=' '.join(parts) if parts else 'I do not have those details in this session.'
        session.add(message,answer);return {'answer':answer,'trace':trace,'session':session}
    if not oid and re.search(r'(what did i (say|ask)|earlier|previously|remind me)',message,re.I):
        recalled=session.recall(message,k=2)
        if recalled:
            best=recalled[0];answer=f"Earlier (turn {best['turn']}), you said: {best['text']}"
            trace.append({'thought':'Recall a relevant earlier user turn.','action':'memory_recall','action_input':message,'observation':str(recalled)})
            session.add(message,answer);return {'answer':answer,'trace':trace,'session':session}
    if oid:
        d=get_order_details(oid);trace.append({'thought':'Validate order reference and retrieve order details.','action':'get_order_details','action_input':oid,'observation':str(d)})
        if 'error' in d:answer='I could not locate that order. Please check the order reference.'
        elif re.search(r'compensation|late|delay',message,re.I):
            c=check_delay_compensation(oid);trace.append({'thought':'Check late-delivery compensation under P01.','action':'check_delay_compensation','action_input':oid,'observation':str(c)});answer=f"Your order was delayed by {c['delay_min']:.0f} minutes. Eligible compensation under P01: INR {c['compensation_inr']}."
        elif re.search(r'risk|refund',message,re.I):
            r=predict_refund_risk(oid);trace.append({'thought':'Estimate refund risk using the trained model.','action':'predict_refund_risk','action_input':oid,'observation':str(r)});answer=f"Estimated refund risk: {r['refund_risk_probability']:.1%}. High risk: {r['is_high_risk']}."
        else:answer='I found the order. Please specify whether you need delivery, payment, or refund assistance.'
    else:
        hits=search_policy(message);trace.append({'thought':'Retrieve relevant policy sections.','action':'search_policy','action_input':message,'observation':str(hits)})
        if hits and hits[0]['score']>=.08:answer=mock_llm(build_prompt(message,hits))
        else:answer='No policy found for this question.'
    session.add(message,answer);return {'answer':answer,'trace':trace,'session':session}
