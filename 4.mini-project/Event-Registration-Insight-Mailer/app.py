import os
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# Get the folder where app.py is located
BASE_DIR = Path(__file__).resolve().parent

# Get the prompts folder
PROMPTS_DIR = BASE_DIR / "prompts"

# Function to load prompt files
def load_prompt(filename):
    prompt_path = PROMPTS_DIR / filename

    if not prompt_path.is_file():
        raise FileNotFoundError(
            f"Prompt file not found: {prompt_path}"
        )

    return prompt_path.read_text(encoding="utf-8")


# --------------------------------------------------
# 1. APPLICATION CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Event Registration Insight & Mailer",
    page_icon="📊",
    layout="wide"
)

load_dotenv()

REQUIRED_COLUMNS = [
    "reg_id",
    "event_name",
    "department",
    "year_of_study",
    "registered_on",
    "attended",
    "feedback_score"
]

PROMPT_DIR = Path(__file__).resolve().parent / "prompts"


# --------------------------------------------------
# 2. GET API KEY SECURELY
# --------------------------------------------------

def get_api_key():

    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GROQ_API_KEY", "")


def get_model():

    try:
        model = st.secrets.get("GROQ_MODEL", "")
    except Exception:
        model = ""

    return (
        model
        or os.getenv("GROQ_MODEL")
        or "llama-3.3-70b-versatile"
    )


# --------------------------------------------------
# 3. CSV VALIDATION
# --------------------------------------------------

def validate_data(df):

    if df.empty:
        return False, "The uploaded CSV is empty."

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        return False, (
            "Missing required columns: "
            + ", ".join(missing)
        )

    df.columns = df.columns.str.strip()

    if df["reg_id"].isna().any():
        return False, "Registration IDs cannot be blank."

    if df["reg_id"].duplicated().any():
        return False, "Duplicate registration IDs found."

    for col in [
        "event_name",
        "department",
        "attended"
    ]:
        if df[col].isna().any():
            return False, f"{col} contains blank values."

        df[col] = df[col].astype(str).str.strip()

    df["attended"] = (
        df["attended"].str.lower().str.title()
    )

    if not df["attended"].isin(["Yes", "No"]).all():
        return False, "Attendance must contain Yes or No."

    df["year_of_study"] = pd.to_numeric(
        df["year_of_study"],
        errors="coerce"
    )

    if (
        df["year_of_study"].isna().any()
        or not df["year_of_study"].between(1, 4).all()
    ):
        return False, "Year of study must be between 1 and 4."

    df["feedback_score"] = pd.to_numeric(
        df["feedback_score"],
        errors="coerce"
    )

    if df.loc[
        df["attended"] == "No",
        "feedback_score"
    ].notna().any():
        return False, "Absent students should have blank feedback."

    valid_feedback = (
        df["feedback_score"].isna()
        | df["feedback_score"].between(1, 5)
    )

    if not valid_feedback.all():
        return False, "Feedback score must be between 1 and 5."

    invalid_attendee_feedback = (
        (df["attended"] == "Yes")
        & df["feedback_score"].isna()
    )

    # Missing feedback is allowed for attendees.
    # It is ignored in the average.

    df["registered_on"] = pd.to_datetime(
        df["registered_on"],
        errors="coerce"
    )

    if df["registered_on"].isna().any():
        return False, "Invalid registration dates found."

    return True, "CSV validation successful!"


# --------------------------------------------------
# 4. DATA ANALYSIS
# --------------------------------------------------

def analyse_data(df):

    total = len(df)

    attended = (
        df["attended"] == "Yes"
    ).sum()

    absent = (
        df["attended"] == "No"
    ).sum()

    attendance_rate = (
        attended / total * 100
        if total > 0 else 0
    )

    average_feedback = df["feedback_score"].mean()

    event_summary = df.groupby(
        "event_name"
    ).agg(
        registrations=("reg_id", "count"),
        attended=("attended",
                   lambda x: (x == "Yes").sum()),
        average_feedback=("feedback_score", "mean")
    ).reset_index()

    event_summary["absent"] = (
        event_summary["registrations"]
        - event_summary["attended"]
    )

    event_summary["attendance_rate"] = (
        event_summary["attended"]
        / event_summary["registrations"]
        * 100
    )

    department_summary = df.groupby(
        "department"
    ).agg(
        registrations=("reg_id", "count"),
        attended=("attended",
                   lambda x: (x == "Yes").sum()),
        average_feedback=("feedback_score", "mean")
    ).reset_index()

    department_summary["absent"] = (
        department_summary["registrations"]
        - department_summary["attended"]
    )

    department_summary["attendance_rate"] = (
        department_summary["attended"]
        / department_summary["registrations"]
        * 100
    )

    return {
        "total": total,
        "attended": int(attended),
        "absent": int(absent),
        "attendance_rate": attendance_rate,
        "average_feedback": average_feedback,
        "event_summary": event_summary,
        "department_summary": department_summary
    }


# --------------------------------------------------
# 5. LOAD PROMPT FILE
# --------------------------------------------------

def load_prompt(filename):

    path = PROMPT_DIR / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {filename}"
        )

    return path.read_text(encoding="utf-8")


# --------------------------------------------------
# 6. CALL GROQ API
# --------------------------------------------------

def generate_ai_response(prompt, api_key):

    if not api_key:
        raise ValueError(
            "Groq API key is missing. Configure your API key."
        )

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=get_model(),
        messages=[
            {
                "role": "system",
                "content": (
                    "You generate professional event "
                    "communication drafts. Follow the "
                    "user's instructions carefully."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4,
        max_tokens=600
    )

    if not response.choices:
        raise ValueError("Groq returned no response choices.")
    choice = response.choices[0]

    content = choice.message.content

    print("Groq finish reason:", choice.finish_reason)
    print("Groq response content:", repr(content))

    if content is None or not str(content).strip():
         raise ValueError(
        f"Groq returned empty content. "
        f"Finish reason: {choice.finish_reason}"
    )
    return content.strip()


# --------------------------------------------------
# 7. FILL EMAIL PLACEHOLDERS
# --------------------------------------------------

def fill_placeholders(text, name, event, department):

    replacements = {
        "{name}": name,
        "{event}": event,
        "{department}": department
    }

    for placeholder, value in replacements.items():
        text = text.replace(placeholder, value)

    remaining = re.findall(
        r"\{[^{}]+\}",
        text
    )

    if remaining:
        raise ValueError(
            "Unfilled placeholders found: "
            + ", ".join(remaining)
        )

    return text


# --------------------------------------------------
# 8. APPLICATION TITLE
# --------------------------------------------------

st.title("📊 Event Registration Insight & Mailer")

st.write(
    "Analyse student registrations, monitor attendance "
    "and generate AI-powered email drafts."
)

st.divider()


# --------------------------------------------------
# 9. CSV UPLOAD
# --------------------------------------------------

st.header("1. Upload Registration Dataset")

uploaded_file = st.file_uploader(
    "Upload event_registrations.csv",
    type=["csv"]
)

if uploaded_file is None:

    st.info("Please upload a CSV file to continue.")
    st.stop()

try:

    df = pd.read_csv(uploaded_file)

except Exception as error:

    st.error(f"Unable to read CSV: {error}")
    st.stop()


# --------------------------------------------------
# 10. VALIDATE UPLOADED DATA
# --------------------------------------------------

is_valid, message = validate_data(df)

if not is_valid:

    st.error(message)
    st.stop()

st.success(message)

st.subheader("Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)

st.write(f"Total records: {len(df)}")

st.divider()


# --------------------------------------------------
# 11. CALCULATE STATISTICS
# --------------------------------------------------

st.header("2. Overall Event Statistics")

results = analyse_data(df)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Registrations",
    results["total"]
)

col2.metric(
    "Attended",
    results["attended"]
)

col3.metric(
    "Absent",
    results["absent"]
)

col4.metric(
    "Attendance Rate",
    f"{results['attendance_rate']:.2f}%"
)

st.metric(
    "Average Feedback",
    (
        f"{results['average_feedback']:.2f}/5"
        if pd.notna(results["average_feedback"])
        else "No feedback"
    )
)

st.divider()


# --------------------------------------------------
# 12. EVENT-WISE DASHBOARD
# --------------------------------------------------

st.header("3. Event-wise Analysis")

st.dataframe(
    results["event_summary"],
    use_container_width=True
)

st.subheader("Event Attendance Rate")

st.bar_chart(
    results["event_summary"].set_index(
        "event_name"
    )["attendance_rate"]
)

st.divider()


# --------------------------------------------------
# 13. DEPARTMENT-WISE DASHBOARD
# --------------------------------------------------

st.header("4. Department-wise Analysis")

st.dataframe(
    results["department_summary"],
    use_container_width=True
)

st.subheader("Department Attendance Rate")

st.bar_chart(
    results["department_summary"].set_index(
        "department"
    )["attendance_rate"]
)

st.divider()


# --------------------------------------------------
# 14. FILTER REGISTRATIONS
# --------------------------------------------------

st.header("5. Filter Registrations")

selected_event = st.selectbox(
    "Select Event",
    ["All"] + sorted(df["event_name"].unique().tolist())
)

selected_department = st.selectbox(
    "Select Department",
    ["All"] + sorted(df["department"].unique().tolist())
)

filtered_df = df.copy()

if selected_event != "All":

    filtered_df = filtered_df[
        filtered_df["event_name"] == selected_event
    ]

if selected_department != "All":

    filtered_df = filtered_df[
        filtered_df["department"] == selected_department
    ]

st.dataframe(
    filtered_df,
    use_container_width=True
)

st.write(
    f"Filtered registrations: {len(filtered_df)}"
)

st.divider()


# --------------------------------------------------
# 15. GROQ API CONFIGURATION
# --------------------------------------------------

st.header("6. AI Email Generation")

api_key = get_api_key()

if not api_key:

    st.warning(
        "Groq API key is not configured. "
        "Dashboard works, but AI features need the key."
    )

# Only aggregate event data is sent for the report.
# Individual registration rows and contact details
# are not sent to Groq.


# --------------------------------------------------
# 16. EMAIL GENERATION SETTINGS
# --------------------------------------------------

st.subheader("Generate Follow-up Email")

event_options = sorted(
    df["event_name"].unique().tolist()
)

selected_email_event = st.selectbox(
    "Choose Event for Email",
    event_options
)

department_options = sorted(
    df["department"].unique().tolist()
)

selected_email_department = st.selectbox(
    "Choose Department",
    department_options
)

email_type = st.selectbox(
    "Choose Email Type",
    [
        "Thank-you Email",
        "We-missed-you Email",
        "New Event Invitation"
    ]
)

recipient_name = st.text_input(
    "Sample recipient name",
    value="Participant"
)

new_event_name = ""

if email_type == "New Event Invitation":

    new_event_name = st.text_input(
        "Upcoming event name"
    )


if st.button("Generate Email Draft"):

    if not api_key:

        st.error("Please configure your Groq API key.")

    elif not recipient_name.strip():

        st.error("Enter a sample recipient name.")

    elif (
        email_type == "New Event Invitation"
        and not new_event_name.strip()
    ):

        st.error("Enter the upcoming event name.")

    else:

        try:

            group = df[
                (df["event_name"] == selected_email_event)
                & (
                    df["department"]
                    == selected_email_department
                )
            ]

            if group.empty:

                st.warning(
                    "No registrations found for this selection."
                )

            elif email_type == "Thank-you Email":

                attended_group = group[
                    group["attended"] == "Yes"
                ]

                if attended_group.empty:

                    st.warning(
                        "No attended students in this group."
                    )

                else:

                    prompt = load_prompt(
                        "thank_you.txt"
                    )

                    prompt += (
                        "\n\nEvent: "
                        + selected_email_event
                        + "\nDepartment: "
                        + selected_email_department
                    )

                    ai_text = generate_ai_response(
                        prompt,
                        api_key
                    )

                    final_email = fill_placeholders(
                        ai_text,
                        recipient_name.strip(),
                        selected_email_event,
                        selected_email_department
                    )

                    st.success("Thank-you email generated!")

                    st.text_area(
                        "Email Preview",
                        final_email,
                        height=250
                    )

            elif email_type == "We-missed-you Email":

                absent_group = group[
                    group["attended"] == "No"
                ]

                if absent_group.empty:

                    st.warning(
                        "No absent students in this group."
                    )

                else:

                    prompt = load_prompt(
                        "we_missed_you.txt"
                    )

                    prompt += (
                        "\n\nEvent: "
                        + selected_email_event
                        + "\nDepartment: "
                        + selected_email_department
                    )

                    ai_text = generate_ai_response(
                        prompt,
                        api_key
                    )

                    final_email = fill_placeholders(
                        ai_text,
                        recipient_name.strip(),
                        selected_email_event,
                        selected_email_department
                    )

                    st.success("Absent-student email generated!")

                    st.text_area(
                        "Email Preview",
                        final_email,
                        height=250
                    )

            else:

                prompt = load_prompt(
                    "invite.txt"
                )

                prompt += (
                    "\n\nUpcoming Event: "
                    + new_event_name.strip()
                    + "\nDepartment: "
                    + selected_email_department
                )

                ai_text = generate_ai_response(
                    prompt,
                    api_key
                )

                final_email = fill_placeholders(
                    ai_text,
                    recipient_name.strip(),
                    new_event_name.strip(),
                    selected_email_department
                )

                st.success("Invitation email generated!")

                st.text_area(
                    "Email Preview",
                    final_email,
                    height=250
                )

        except Exception as error:

            st.error(
                f"Email generation failed: {error}"
            )


st.divider()


# --------------------------------------------------
# 17. HOD EVENT REPORT
# --------------------------------------------------

st.header("7. AI Event Report for HOD")

report_event = st.selectbox(
    "Choose Event for HOD Report",
    event_options
)

if st.button("Generate HOD Report"):

    if not api_key:

        st.error("Please configure the Groq API key.")

    else:

        try:

            event_data = results["event_summary"]

            selected_summary = event_data[
                event_data["event_name"] == report_event
            ]

            if selected_summary.empty:

                st.warning("No event data available.")

            else:

                # Send only calculated summary information.
                report_data = (
                    selected_summary.iloc[0].to_dict()
                )

                prompt = load_prompt(
                    "hod_report.txt"
                )

                prompt += (
                    "\n\nCalculated event statistics:\n"
                    + str(report_data)
                )

                hod_report = generate_ai_response(
                    prompt,
                    api_key
                )

                st.subheader("HOD Report")

                st.write(hod_report)

        except Exception as error:

            st.error(
                f"Report generation failed: {error}"
            )


st.divider()

st.caption(
    "Event Registration Insight & Mailer | "
    "Generative AI Mini Project AI-23"
)
