# Model registry

| Version | Artifact | Dataset | Test ROC-AUC | Test F1 | Notes |
|---|---|---|---:|---:|---|
| v1 | model_v1.pkl | synthetic orders | 0.9377 | 0.4274 | untuned Random Forest baseline |
| v2 | model_v2.pkl | synthetic orders | 0.9378 | see threshold table | tuned Random Forest; CV AUC shown, not test AUC |
| text-v1 | ticket_tfidf_v1.pkl | synthetic tickets | n/a | see docs/text_report.md | TF-IDF + Logistic Regression |
