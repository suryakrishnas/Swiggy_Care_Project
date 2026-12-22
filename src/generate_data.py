"""Deterministic synthetic Swiggy-style data generator. Run from repository root."""
from pathlib import Path
import numpy as np, pandas as pd
SEED=2604
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data'/'raw'
POLICIES='# Swiggy Care Policy Handbook\n\n## P01 — Late delivery compensation\nIf an order arrives 30–59 minutes after the promised delivery time, eligible customers may receive INR 50. At 60 minutes or more, eligible customers may receive INR 100. Under 30 minutes: no delay compensation. Check order details before confirming.\n\n## P02 — Refund timelines\nUPI refunds usually take 2–5 business days. Card refunds usually take 5–7 business days. Wallet refunds usually take 24 hours. Bank processing may vary; never promise an exact posting time.\n\n## P03 — Wrong or missing items\nAsk the customer to identify the missing or incorrect item and provide an order reference. Eligible cases may receive a refund or redelivery after verification.\n\n## P04 — Payment failure\nIf payment failed but money was debited, advise the customer that the reversal is generally automatic within 5–7 business days. Do not ask for full card or UPI credentials.\n\n## P05 — Food quality\nFor stale, spoiled, or unsafe food, ask the customer to stop consuming it and report the issue promptly with order details. Escalate for review; do not guarantee compensation.\n\n## P06 — Cancellation before restaurant acceptance\nOrders may generally be cancelled without a cancellation fee before the restaurant accepts. Confirm the current order state first.\n\n## P07 — Cancellation after restaurant acceptance\nAfter restaurant acceptance, cancellation fees may apply because preparation may have started. The applicable amount depends on the order state shown in the app.\n\n## P08 — Promo codes\nOnly one promotional code can be applied per order unless the offer explicitly says otherwise. Eligibility, minimum basket value, and expiry conditions apply.\n\n## P09 — Registered mobile number\nCustomers can update their registered mobile number from Account/Profile settings after completing the in-app verification process. Support must not request an OTP or password.\n\n## P10 — Gold membership delivery benefits\nGold membership benefits apply only to eligible orders and locations. Delivery fees and other conditions are displayed at checkout; do not promise free delivery on every order.\n\n## P11 — Cash on delivery limits\nCash on delivery may be unavailable above INR 2,000 or for selected locations/orders. The payment options shown at checkout are authoritative.\n\n## P12 — App and account troubleshooting\nFor app freezes, ask the customer to update the app, restart it, and retry on a stable connection. If the issue continues, collect device/app details and escalate. Do not request passwords or OTPs.\n'
def main():
    rng=np.random.default_rng(SEED); RAW.mkdir(parents=True,exist_ok=True)
    n=4000; ids=np.arange(1,n+1); cust=np.concatenate([np.arange(1,1049),rng.integers(1,1049,n-1048)]); rng.shuffle(cust)
    cities=rng.choice(['Metro','Tier-2'],n,p=[.62,.38]); pay=rng.choice(['UPI','Card','Wallet','COD'],n,p=[.48,.27,.15,.10]); weather=rng.choice(['Clear','Rain','Heavy Rain'],n,p=[.65,.25,.10])
    value=np.clip(rng.gamma(2.1,260,n)+100,80,2500); value[rng.choice(n,8,replace=False)]=rng.uniform(4500,9000,8)
    dist=np.clip(rng.gamma(2.0,2.5,n),.3,25); actual=np.maximum(8,rng.normal(30+dist*2+(weather=='Rain')*9+(weather=='Heavy Rain')*20,9,n)); promised=np.maximum(15,actual-rng.normal(8,10,n))
    delay=np.maximum(0,actual-promised)
    # Fixed acceptance-test examples from the capstone brief.
    for oid,mins in {266:104,47:58,9:30,1:29,2:8}.items(): actual[oid-1]=promised[oid-1]+mins
    delay=np.maximum(0,actual-promised); rating=rng.integers(1,6,n).astype(float); age=rng.integers(18,66,n).astype(float)
    membership=rng.choice(['Basic','Silver','Gold'],n,p=[.58,.27,.15]); cuisine=rng.choice(['Indian','Chinese','Fast Food','South Indian','Other'],n)
    risk_score=delay + 22*(weather=='Heavy Rain') + 12*(rating<=2) + 0.012*value + rng.normal(0,8,n)
    y=np.zeros(n,dtype=int); y[np.argsort(risk_score)[-427:]]=1
    dates=pd.Timestamp('2025-01-01')+pd.to_timedelta(rng.integers(0,365,n),unit='D')
    orders=pd.DataFrame({'order_id':[f'ORD{i:06d}' for i in ids],'customer_id':[f'C{i:05d}' for i in cust],'order_date':dates.strftime('%d-%m-%Y'),'order_value':value.round(2),'items_count':rng.integers(1,8,n),'distance_km':dist.round(2),'promised_delivery_time_min':promised.round(1),'actual_delivery_time_min':actual.round(1),'delay_min_raw':delay.round(1),'restaurant_rating':rating,'customer_age':age,'membership_tier':membership,'city_tier':cities,'payment_mode':pay,'weather':weather,'cuisine':cuisine,'refund_requested':y,'restaurant_id':[f'R{i:04d}' for i in rng.integers(1,501,n)],'delivery_partner_id':[f'D{i:04d}' for i in rng.integers(1,801,n)],'order_status':rng.choice(['delivered','cancelled'],n,p=[.94,.06]),'customer_tenure_days':rng.integers(1,1600,n)})
    # Deliberate missingness and exact duplicates/outliers, as described in the assignment.
    orders.loc[rng.choice(n,169,replace=False),'restaurant_rating']=np.nan
    orders.loc[rng.choice(n,195,replace=False),'customer_age']=np.nan
    orders=pd.concat([orders,orders.sample(80,random_state=SEED)],ignore_index=True)
    orders.to_csv(RAW/'orders.csv',index=False)
    classes=['late_delivery','wrong_or_missing_item','payment_failure','refund_status','food_quality','app_or_account']
    phrases={classes[0]:['my order is late','food has not arrived','delivery is delayed'],classes[1]:['missing item in my bag','wrong dish received','item is not there'],classes[2]:['payment failed but amount debited','upi transaction failed','card charged twice'],classes[3]:['where is my refund','refund not credited','refund status please'],classes[4]:['food was stale','quality is very poor','food smells bad'],classes[5]:['app freezes on cart','cannot login to account','application keeps crashing']}
    rows=[]
    for i in range(900):
        c=classes[i%6]; t=rng.choice(phrases[c]);
        if rng.random()<.25:t+=' and also the app is slow'
        t=f'{t} ORD{rng.integers(1,4001):06d} #help @support'
        rows.append({'ticket_id':f'TKT{i+1:05d}','customer_id':f'C{rng.integers(1,1049):05d}','order_id':f'ORD{rng.integers(1,4001):06d}','ticket_text':t,'category':c,'created_at':str(pd.Timestamp('2025-06-01')+pd.Timedelta(days=int(rng.integers(0,180))))})
    pd.DataFrame(rows).to_csv(RAW/'tickets.csv',index=False)
    (RAW/'policies.md').write_text(POLICIES,encoding='utf-8')
    print(f'Generated {len(orders)} raw orders (including 80 duplicates), 900 tickets and 12 policy sections.')
if __name__=='__main__':main()
