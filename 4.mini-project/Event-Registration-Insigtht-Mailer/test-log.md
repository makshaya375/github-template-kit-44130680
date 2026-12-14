streamlit
# Test Log – Event Registration Insight & Mailer

| Test | Input / Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Valid CSV with 150 rows | Upload successful | Pending | Pending |
| 2 | Empty CSV | Error displayed | Pending | Pending |
| 3 | Missing required column | Validation error | Pending | Pending |
| 4 | Invalid attendance value | Validation error | Pending | Pending |
| 5 | Duplicate registration ID | Validation error | Pending | Pending |
| 6 | Event with zero attendees | Attendance = 0% | Pending | Pending |
| 7 | Department with one registration | Correct percentage | Pending | Pending |
| 8 | Thank-you email | Correct email draft | Pending | Pending |
| 9 | We-missed-you email | Correct email draft | Pending | Pending |
| 10 | New event invitation | Correct invitation | Pending | Pending |
| 11 | Missing API key | Clear error message | Pending | Pending |
| 12 | HOD report | One-paragraph report | Pending | Pending |
| 13 | Unfilled placeholder check | No placeholders remain | Pending | Pending |

## Prompt Improvement

Original prompt:
Generate a thank-you email.

Improved prompt:
Generate a professional and friendly thank-you email.
Mention the event name and department.
Preserve {name}, {event}, and {department}.
Use a suitable subject and professional closing.

## Retest

Record the actual output quality before and after
the prompt change.

Do not mark a test as passed until it has been executed.
