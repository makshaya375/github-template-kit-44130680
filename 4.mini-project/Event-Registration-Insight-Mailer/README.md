
# Event Registration Insight & Mailer

## 1. Project Overview

Event Registration Insight & Mailer is an AI-powered application developed using Python and Streamlit.

It analyses student event registration data, calculates attendance statistics and generates personalised email drafts for different student groups.

It also generates an event summary report for the Head of Department (HOD).

## 2. Problem Statement

Managing event registrations and attendance manually can be time-consuming.

Event coordinators need an easy way to:
- Monitor student registrations.
- Track attendance.
- Analyse event performance.
- Send appropriate follow-up communications.
- Prepare event reports for the HOD.

This project helps simplify these tasks using data analysis and Generative AI.

## 3. Dataset

Dataset: event_registrations.csv

Minimum records: 120

Dataset columns:
- reg_id
- event_name
- department
- year_of_study
- registered_on
- attended
- feedback_score

Dataset source: Synthetic sample dataset.

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Generative AI
- CSV

## 5. Project Features

### CSV Upload
Upload and preview student registration data.

### Attendance Dashboard
Display total registrations, attended students, absent students and attendance rate.

### Event-wise Analysis
Calculate and display attendance statistics for individual events.

### Department-wise Analysis
Analyse attendance based on student departments.

### AI Email Drafting
Generate three types of personalised emails:

1. Thank-you Email
2. We-missed-you Email
3. New Event Invitation

Users can review and copy the generated email drafts.

### HOD Report
Generate a one-paragraph event report using AI.

## 6. AI Workflow

1. User uploads the registration CSV.
2. Pandas validates and analyses the dataset.
3. Calculated statistics are displayed in Streamlit.
4. User selects an email type.
5. Python loads the corresponding prompt.
6. Groq API generates the email draft.
7. Python fills the required placeholders.
8. The generated email is displayed for review and copying.
9. The HOD report can also be generated.

## 7. Prompts Used

The project uses separate prompt files:

- thank_you.txt
- we_missed_you.txt
- invite.txt
- hod_report.txt

These prompts guide the AI to generate appropriate messages and reports.

## 8. Model Information

AI Provider: Groq API

Model Used: [Enter the actual model configured in app.py]

## 9. Sample Email Draft

Example: Thank-you Email

Subject: Thank You for Attending the Event

Dear Rahul,

Thank you for participating in our event.
We appreciate your interest and active participation.

We hope you found the session informative and useful.

Best Regards,
Event Coordination Team

Note: This is an illustrative sample email.

## 10. Testing

The application is tested using different registration datasets and email-generation scenarios.

Detailed test results are recorded in test-log.md.

## 11. Improvement and Retesting

Improvement:
Added an email preview and copy option to make generated email drafts easier to review and reuse.

Retesting:
Tested the generated email display and copy functionality.

Actual test result: [Update after testing]

## 12. Responsible AI

- No real email addresses are sent to the AI API.
- Placeholders are filled using Python.
- Unfilled placeholders are checked.
- API keys are stored securely.
- No real personal or confidential student data is used.
- Statistical calculations are performed using Pandas.

## 13. System Design

The system consists of a Streamlit interface, Python processing, Pandas data analysis and Groq API integration.

## 14. Application Screenshot

![Application Screenshot](streamlit_app.png)

## 15. Live Application

[Open Live Streamlit Application](PASTE_YOUR_LIVE_APP_URL_HERE)

## 16. Conclusion

The Event Registration Insight & Mailer simplifies event registration analysis, attendance monitoring and follow-up email drafting through Python, Streamlit and Generative AI.
