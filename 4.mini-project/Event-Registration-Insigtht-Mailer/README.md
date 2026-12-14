
# Event Registration Insight & Mailer

## 1. Project Overview

Event Registration Insight & Mailer is a
Generative AI-based application that analyses
student event registrations and generates
personalised follow-up email drafts.

## 2. Problem Statement

Event coordinators need to manually analyse
registration records, calculate attendance
and prepare follow-up emails.

This project simplifies the process using
Python, Pandas, Streamlit and Groq API.

## 3. Technologies Used

- Python
- Pandas
- Streamlit
- Groq API
- Large Language Model
- CSV

## 4. Dataset

File: event_registrations.csv

Minimum records: 120

Columns:
- reg_id
- event_name
- department
- year_of_study
- registered_on
- attended
- feedback_score

The included dataset contains synthetic sample data.

## 5. Main Features

- CSV upload and validation
- Attendance statistics
- Event-wise analysis
- Department-wise analysis
- Average feedback calculation
- Interactive dashboard
- AI thank-you email
- AI we-missed-you email
- New event invitation
- HOD event report
- Placeholder validation

## 6. AI Workflow

1. User selects the required email type.
2. Python loads the corresponding prompt.
3. The prompt is sent to Groq API.
4. The LLM generates the email draft.
5. Python replaces placeholders.
6. The application checks for unfilled placeholders.
7. Streamlit displays the email preview.

## 7. Model Used

Configured through GROQ_MODEL.
Record the exact model successfully used.

## 8. Installation

Create a virtual environment:

python -m venv venv

Activate the environment.

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## 9. API Configuration

Set GROQ_API_KEY in local Streamlit secrets
or the local .env file.

Never commit API keys.

## 10. Testing

See test-log.md for test scenarios,
actual results and pass/fail status.

## 11. Responsible AI

- No real contact details are sent to Groq.
- Only required data is sent to the AI.
- All numerical calculations use Pandas.
- Email drafts are reviewed before use.
- No personal or confidential dataset is used.

## 12. Prompt Improvement

Record the original prompt, improved prompt
and actual retest result.

## 13. Deployment

Deployed using Streamlit Community Cloud.

Live Application:
Add your deployed application URL here.
