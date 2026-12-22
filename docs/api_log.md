# API request/response log

Command: `uvicorn app:app --reload` (requests reproduced with FastAPI TestClient for this run).

## GET /health
Request: `GET /health`
Response (200): `{"status": "ok", "model_version": "v2"}`

## POST /predict-risk — example 1
Request: `{"customer_id": "C00001", "order_value": 420.0, "items_count": 2, "distance_km": 4.2, "promised_delivery_time_min": 30.0, "actual_delivery_time_min": 75.0, "restaurant_rating": 4.0, "customer_age": 32.0, "membership_tier": "Gold", "city_tier": "Metro", "payment_mode": "UPI", "weather": "Rain", "cuisine": "Indian", "order_date": "01-01-2025"}`
Response (200, 123.52 ms): `{"refund_risk_probability": 0.2723948530032536, "risk_threshold": 0.2, "is_high_risk": true}`

## POST /predict-risk — example 2
Request: `{"customer_id": "C00001", "order_value": 1500, "items_count": 2, "distance_km": 12, "promised_delivery_time_min": 30.0, "actual_delivery_time_min": 110, "restaurant_rating": 4.0, "customer_age": 32.0, "membership_tier": "Gold", "city_tier": "Metro", "payment_mode": "UPI", "weather": "Heavy Rain", "cuisine": "Indian", "order_date": "01-01-2025"}`
Response (200, 76.91 ms): `{"refund_risk_probability": 0.7434719240154639, "risk_threshold": 0.2, "is_high_risk": true}`

## POST /predict-risk — example 3
Request: `{"customer_id": "C00001", "order_value": 420.0, "items_count": 2, "distance_km": 4.2, "promised_delivery_time_min": 30.0, "actual_delivery_time_min": 35, "restaurant_rating": 4.0, "customer_age": 32.0, "membership_tier": "Basic", "city_tier": "Metro", "payment_mode": "Card", "weather": "Rain", "cuisine": "Indian", "order_date": "01-01-2025"}`
Response (200, 61.44 ms): `{"refund_risk_probability": 0.04134560021027772, "risk_threshold": 0.2, "is_high_risk": false}`

## POST /predict-risk — invalid payload
Request: `{"customer_id":"C1","order_value":-1,"items_count":0}`
Response (422): `{"detail": [{"type": "greater_than_equal", "loc": ["body", "order_value"], "msg": "Input should be greater than or equal to 0", "input": -1, "ctx": {"ge": 0.0}}, {"type": "greater_than_equal", "loc": ["body", "items_count"], "msg": "Input should be greater than or equal to 1", "input": 0, "ctx": {"ge": 1}}, {"type": "missing", "loc": ["body", "distance_km"], "msg": "Field required", "input": {"customer_id": "C1", "order_value": -1, "items_count": 0}}, {"type": "missing", "loc": ["body", "promised_delivery_time_min"], "msg": "Field required", "input": {"customer_id": "C1", "order_value": -1, "items_count": 0}}, {"type": "missing", "loc": ["body", "actual_delivery_time_min"], "msg": "Field required", "input": {"customer_id": "C1", "order_value": -1, "items_count": 0}}, {"type": "missing", "loc": ["body", "restaurant_rating"], "msg": "Field required", "input": {"customer_id": "C1", "order_value": -1, "items_count": 0}}, {"type": "missing", "loc": ["body", "customer_age"], "msg": "Field required", "input": {"customer_id": "C1", "order_value": -1, "items_count": 0}}]}`

## POST /triage — example 1
Request: `{"text": "my order has not arrived and it is late"}`
Response (200, 3.15 ms): `{"category": "late_delivery", "confidence": 0.9389702142008529}`

## POST /triage — example 2
Request: `{"text": "payment failed but amount was debited"}`
Response (200, 2.17 ms): `{"category": "payment_failure", "confidence": 0.9316205692875279}`

## POST /triage — example 3
Request: `{"text": "the food was stale and smells bad"}`
Response (200, 2.48 ms): `{"category": "food_quality", "confidence": 0.9706849027277752}`

## POST /triage — invalid payload
Request: `{"text":""}`
Response (422): `{"detail": [{"type": "string_too_short", "loc": ["body", "text"], "msg": "String should have at least 1 character", "input": "", "ctx": {"min_length": 1}}]}`

## POST /ask — example 1
Request: `{"message": "How long does a card refund take?", "session_id": "log1"}`
Response (200, 5.56 ms): `{"answer": "[P02] ## P02 \u2014 Refund timelines", "trace": [{"thought": "Retrieve relevant policy sections.", "action": "search_policy", "action_input": "How long does a card refund take?", "observation": "[{'id': 'P02', 'text': '## P02 \u2014 Refund timelines\\nUPI refunds usually take 2\u20135 business days. Card refunds usually take 5\u20137 business days. Wallet refunds usually take 24 hours. Bank processing may vary; never promise an exact posting time.', 'score': 0.2944551629227563}, {'id': 'P03', 'text': '## P03 \u2014 Wrong or missing items\\nAsk the customer to identify the missing or incorrect item and provide an order reference. Eligible cases may receive a refund or redelivery after verification.', 'score': 0.06681519808793464}, {'id': 'P04', 'text': '## P04 \u2014 Payment failure\\nIf payment failed but money was debited, advise the customer that the reversal is generally automatic within 5\u20137 business days. Do not ask for full card or UPI credentials.', 'score': 0.06377203015688508}]"}]}`

## POST /ask — example 2
Request: `{"message": "Can I use two promo codes?", "session_id": "log2"}`
Response (200, 4.07 ms): `{"answer": "[P08] ## P08 \u2014 Promo codes", "trace": [{"thought": "Retrieve relevant policy sections.", "action": "search_policy", "action_input": "Can I use two promo codes?", "observation": "[{'id': 'P08', 'text': '## P08 \u2014 Promo codes\\nOnly one promotional code can be applied per order unless the offer explicitly says otherwise. Eligibility, minimum basket value, and expiry conditions apply.', 'score': 0.28146576457379896}, {'id': 'P09', 'text': '## P09 \u2014 Registered mobile number\\nCustomers can update their registered mobile number from Account/Profile settings after completing the in-app verification process. Support must not request an OTP or password.', 'score': 0.0479826160540144}, {'id': 'P11', 'text': '## P11 \u2014 Cash on delivery limits\\nCash on delivery may be unavailable above INR 2,000 or for selected locations/orders. The payment options shown at checkout are authoritative.', 'score': 0.0}]"}]}`

## POST /ask — example 3
Request: `{"message": "My app freezes in the cart", "session_id": "log3"}`
Response (200, 3.90 ms): `{"answer": "[P12] ## P12 \u2014 App and account troubleshooting", "trace": [{"thought": "Retrieve relevant policy sections.", "action": "search_policy", "action_input": "My app freezes in the cart", "observation": "[{'id': 'P12', 'text': '## P12 \u2014 App and account troubleshooting\\nFor app freezes, ask the customer to update the app, restart it, and retry on a stable connection. If the issue continues, collect device/app details and escalate. Do not request passwords or OTPs.', 'score': 0.2726050166959848}, {'id': 'P07', 'text': '## P07 \u2014 Cancellation after restaurant acceptance\\nAfter restaurant acceptance, cancellation fees may apply because preparation may have started. The applicable amount depends on the order state shown in the app.', 'score': 0.17621952883706224}, {'id': 'P09', 'text': '## P09 \u2014 Registered mobile number\\nCustomers can update their registered mobile number from Account/Profile settings after completing the in-app verification process. Support must not request an OTP or password.', 'score': 0.08785613850402793}]"}]}`

## POST /ask — invalid payload
Request: `{"message":"","session_id":"invalid"}`
Response (422): `{"detail": [{"type": "string_too_short", "loc": ["body", "message"], "msg": "String should have at least 1 character", "input": "", "ctx": {"min_length": 1}}]}`
