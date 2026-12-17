# AI Customer Support Assistant 🤖
## Live Demo

[Try my AI Customer Support Assistant](https://ebilin-ai-support.streamlit.app/)

## Project Overview

This project demonstrates an intelligent customer
support chatbot that uses machine learning and
natural language processing to identify customer
issues and provide automated responses.

The application includes an interactive web
interface developed using Streamlit.

## Key Features

- Customer intent classification
- Automated support responses
- Rule-based sentiment analysis
- Model confidence scoring
- Low-confidence fallback responses
- Human support recommendations
- Interactive chatbot interface

## Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Logistic Regression
- Matplotlib
- Seaborn
- Joblib
- Streamlit

## Dataset

The project uses 48 synthetic customer
messages across six intent categories.

- Login
- Billing
- Playback
- Cancellation
- Greeting
- Escalation

No real customer information is used.

## Model Performance

| Metric | Result |
|---|---|
| Training samples | 36 |
| Testing samples | 12 |
| Test accuracy | 66.67% |
| Correct predictions | 8 |
| Incorrect predictions | 4 |

## Confusion Matrix

![Confusion Matrix](confusion_matrix.png)

## Project Files

| File | Description |
|---|---|
| app.py | Streamlit application |
| ai-customer-support-chatbot.ipynb | Model development |
| customer_support_dataset.csv | Synthetic training data |
| customer_support_model.joblib | Trained ML model |
| confusion_matrix.png | Evaluation visualization |
| requirements.txt | Project dependencies |

## How to Run

1. Clone or download this repository.
2. Install the dependencies using:
   pip install -r requirements.txt
3. Launch the application using:
   python -m streamlit run app.py
4. Open the local URL in your browser.

## Limitations

The model was trained on a small synthetic
dataset. Predictions and sentiment labels
may be incorrect. Model scores are not
calibrated confidence estimates.

Human escalation is simulated.

## Future Improvements

- Expand the training dataset.
- Improve classification accuracy.
- Implement advanced sentiment analysis.
- Integrate large language models.
- Add REST API integration.

## Development Assistance

ChatGPT was used as a learning assistant
for code development, explanations,
debugging and project documentation.

## Author

Ebilin Mariyam Alexander

Honours Bachelor of Artificial Intelligence
Durham College, Ontario, Canada

## Disclaimer

This is an independent educational prototype,
not a production customer support system.
