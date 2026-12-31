# Scam Message Detector
Classifies an SMS as spam or genuine.

**Live demo:** https://vedant-spam-detector.streamlit.app

## Data
UCI SMS Spam Collection, 5,171 messages after removing duplicates (653 spam).

## Method
TF-IDF features. Compared three models with 5-fold cross-validation:

| Model | Spam precision | Spam recall |
|---|---|---|
| Naive Bayes | 100% | 59.6% |
| Logistic Regression | 89.9% | 92.9% |
| Linear SVM (chosen) | 95.1% | 92.0% |

## Test results
On 1,293 unseen messages: 96.8% precision, 91.4% recall.
5 genuine messages flagged, 14 spam messages missed.

## Limitations
The data is old and not India-specific. It misses some scams, such as
"Congratulations you have won 5000 rs" and fake job fee messages.

## Next steps
Add Indian scam examples and measure results on them separately.
