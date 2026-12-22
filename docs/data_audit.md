# Data audit

{
  "shape": [
    4080,
    21
  ],
  "dtypes": {
    "order_id": "object",
    "customer_id": "object",
    "order_date": "object",
    "order_value": "float64",
    "items_count": "int64",
    "distance_km": "float64",
    "promised_delivery_time_min": "float64",
    "actual_delivery_time_min": "float64",
    "delay_min_raw": "float64",
    "restaurant_rating": "float64",
    "customer_age": "float64",
    "membership_tier": "object",
    "city_tier": "object",
    "payment_mode": "object",
    "weather": "object",
    "cuisine": "object",
    "refund_requested": "int64",
    "restaurant_id": "object",
    "delivery_partner_id": "object",
    "order_status": "object",
    "customer_tenure_days": "int64"
  },
  "missing": {
    "order_id": 0,
    "customer_id": 0,
    "order_date": 0,
    "order_value": 0,
    "items_count": 0,
    "distance_km": 0,
    "promised_delivery_time_min": 0,
    "actual_delivery_time_min": 0,
    "delay_min_raw": 0,
    "restaurant_rating": 172,
    "customer_age": 199,
    "membership_tier": 0,
    "city_tier": 0,
    "payment_mode": 0,
    "weather": 0,
    "cuisine": 0,
    "refund_requested": 0,
    "restaurant_id": 0,
    "delivery_partner_id": 0,
    "order_status": 0,
    "customer_tenure_days": 0
  },
  "duplicates": 80,
  "describe": "       order_value  items_count  distance_km  promised_delivery_time_min  actual_delivery_time_min  delay_min_raw  restaurant_rating  customer_age  refund_requested  customer_tenure_days\ncount  4080.000000  4080.000000  4080.000000                 4080.000000               4080.000000    4080.000000        3908.000000   3881.000000       4080.000000           4080.000000\nmean    653.020605     3.991667     5.032566                   37.218211                 44.493505       8.520343           3.002815     41.741819          0.106373            804.631373\nstd     469.805251     1.984477     3.533692                   15.518819                 13.228085       7.741464           1.415206     13.880299          0.308352            466.282144\nmin     108.130000     1.000000     0.300000                   15.000000                  8.000000       0.000000           1.000000     18.000000          0.000000              1.000000\n25%     365.820000     2.000000     2.380000                   25.100000                 35.200000       1.100000           2.000000     30.000000          0.000000            398.750000\n50%     552.510000     4.000000     4.230000                   35.950000                 43.750000       7.500000           3.000000     42.000000          0.000000            815.500000\n75%     820.175000     6.000000     6.860000                   47.400000                 52.800000      13.600000           4.000000     54.000000          0.000000           1208.250000\nmax    8829.720000     7.000000    25.000000                  105.100000                119.000000     104.000000           5.000000     65.000000          1.000000           1599.000000"
}
