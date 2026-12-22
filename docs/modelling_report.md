# Modelling report

```json
{
  "segmentation": {
    "2": {
      "inertia": 2222.9708443452437,
      "silhouette": 0.32728731854505044
    },
    "3": {
      "inertia": 1744.7417658844156,
      "silhouette": 0.29074897402575556
    },
    "4": {
      "inertia": 1394.9553987896704,
      "silhouette": 0.31004397058299304
    },
    "5": {
      "inertia": 1174.1479177470703,
      "silhouette": 0.29891616309787084
    },
    "6": {
      "inertia": 1054.6404437980352,
      "silhouette": 0.26535201897479965
    }
  },
  "refund_model": {
    "metrics": {
      "logistic": {
        "cv_auc_mean": 0.9454267335034687,
        "cv_auc_std": 0.011292319448850677,
        "accuracy": 0.87125,
        "precision": 0.4444444444444444,
        "recall": 0.8470588235294118,
        "f1": 0.582995951417004,
        "roc_auc": 0.9443850267379679,
        "confusion_matrix": [
          [
            625,
            90
          ],
          [
            13,
            72
          ]
        ]
      },
      "random_forest": {
        "cv_auc_mean": 0.9315197577455653,
        "cv_auc_std": 0.01637461820010706,
        "accuracy": 0.91625,
        "precision": 0.78125,
        "recall": 0.29411764705882354,
        "f1": 0.42735042735042733,
        "roc_auc": 0.9377128753599342,
        "confusion_matrix": [
          [
            708,
            7
          ],
          [
            60,
            25
          ]
        ]
      }
    },
    "grid_best_params": {
      "max_depth": null,
      "min_samples_leaf": 5
    },
    "grid_cv_auc": 0.9378268049116294,
    "thresholds": {
      "0.2": {
        "tn": 582,
        "fp": 133,
        "fn": 5,
        "tp": 80,
        "precision": 0.3755868544600939,
        "recall": 0.9411764705882353,
        "f1": 0.5369127516778524,
        "cost_inr": 2595
      },
      "0.3": {
        "tn": 629,
        "fp": 86,
        "fn": 12,
        "tp": 73,
        "precision": 0.4591194968553459,
        "recall": 0.8588235294117647,
        "f1": 0.5983606557377049,
        "cost_inr": 2730
      },
      "0.4": {
        "tn": 652,
        "fp": 63,
        "fn": 21,
        "tp": 64,
        "precision": 0.5039370078740157,
        "recall": 0.7529411764705882,
        "f1": 0.6037735849056604,
        "cost_inr": 3465
      },
      "0.5": {
        "tn": 680,
        "fp": 35,
        "fn": 32,
        "tp": 53,
        "precision": 0.6022727272727273,
        "recall": 0.6235294117647059,
        "f1": 0.6127167630057804,
        "cost_inr": 4365
      }
    },
    "risk_threshold": 0.2,
    "feature_columns": [
      "order_value",
      "items_count",
      "distance_km",
      "promised_delivery_time_min",
      "actual_delivery_time_min",
      "delay_min_raw",
      "restaurant_rating",
      "customer_age",
      "customer_tenure_days",
      "is_high_value_order",
      "delay_min",
      "delay_ratio",
      "value_per_item",
      "order_month",
      "order_dayofweek",
      "is_weekend",
      "membership_ordinal",
      "city_tier_Metro",
      "city_tier_Tier-2",
      "cuisine_Chinese",
      "cuisine_Fast Food",
      "cuisine_Indian",
      "cuisine_Other",
      "cuisine_South Indian",
      "payment_mode_COD",
      "payment_mode_Card",
      "payment_mode_UPI",
      "payment_mode_Wallet",
      "weather_Clear",
      "weather_Heavy Rain",
      "weather_Rain",
      "distance_band_far",
      "distance_band_medium",
      "distance_band_near",
      "distance_band_very_far",
      "segment_code"
    ],
    "test_rows": 800,
    "train_rows": 3200
  }
}
```
