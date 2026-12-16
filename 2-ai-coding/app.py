
import streamlit as st
import re
from pathlib import Path
from datetime import datetime

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Invoice Email Extraction",
    page_icon="📧",
    layout="centered"
)

# ---------------------------------
# PROJECT FILE PATH
# ---------------------------------

BASE_DIR = Path(__file__).parent
LOG_FILE = BASE_DIR / "log.md"


# ---------------------------------
# FIVE SAMPLE INVOICE EMAILS
# ---------------------------------

sample_emails = [
    """Subject: Invoice Payment Confirmation

Customer Name: Rahul Sharma
Payment Amount: Rs. 2500
Payment Date: 16-12-2026

Dear Customer,
Your invoice payment has been received successfully.""",

    """Subject: Invoice Payment Details

Customer Name: Priya Kumar
Payment Amount: Rs. 1800
Payment Date: 15-12-2026

Dear Priya,
Your payment has been completed successfully.""",

    """Subject: Payment Receipt

Customer Name: Arjun Raj
Payment Amount: Rs. 3200
Payment Date: 14-12-2026

Thank you for your payment.
Your invoice has been processed.""",

    """Subject: Invoice Confirmation

Customer Name: Sneha Devi
Payment Amount: Rs. 4500
Payment Date: 13-12-2026

Your invoice payment was successful.""",

    """Subject: Payment Successful

Customer Name: Karthik Kumar
Payment Amount: Rs. 1200
Payment Date: 12-12-2026

We have received your payment.
Thank you."""
]


# ---------------------------------
# EMAIL DATA EXTRACTION FUNCTION
# ---------------------------------

def extract_invoice_data(email_text):

    name_pattern = r"(?:customer\s+name|name|billed\s+to)\s*[:\-]\s*(.+)"
    payment_pattern = (
        r"(?:payment\s+amount|amount\s+paid|total\s+amount|"
        r"payment|amount|total)\s*[:\-]\s*"
        r"((?:Rs\.?|INR|₹|\$)?\s*[\d,]+(?:\.\d{1,2})?)"
    )
    date_pattern = (
        r"(?:payment\s+date|invoice\s+date|date)"
        r"\s*[:\-]\s*(.+)"
    )

    name_match = re.search(
        name_pattern, email_text, re.IGNORECASE | re.MULTILINE
    )

    payment_match = re.search(
        payment_pattern, email_text, re.IGNORECASE | re.MULTILINE
    )

    date_match = re.search(
        date_pattern, email_text, re.IGNORECASE | re.MULTILINE
    )

    extracted_data = {
        "Name": name_match.group(1).strip() if name_match else "Not Found",
        "Payment": payment_match.group(1).strip() if payment_match else "Not Found",
        "Date": date_match.group(1).strip() if date_match else "Not Found"
    }

    return extracted_data


# ---------------------------------
# SAVE RESULTS INTO LOG.MD
# ---------------------------------

def save_to_log(email_number, extracted_data):

    if not LOG_FILE.exists():
        LOG_FILE.write_text(
            "# Invoice Email Extraction Results\n\n",
            encoding="utf-8"
        )

    with open(LOG_FILE, "a", encoding="utf-8") as file:

        file.write(f"\n## Email {email_number}\n\n")
        file.write(f"- **Name:** {extracted_data['Name']}\n")
        file.write(f"- **Payment:** {extracted_data['Payment']}\n")
        file.write(f"- **Date:** {extracted_data['Date']}\n")
        file.write(
            f"- **Processed At:** {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n"
        )
        file.write("\n---\n")


# ---------------------------------
# STREAMLIT USER INTERFACE
# ---------------------------------

st.title("📧 Invoice Email Data Extraction")

st.write(
    "Paste an invoice email below to automatically "
    "extract customer name, payment amount and date."
)

st.info("Process five sample invoice emails one by one.")


# Display sample emails

with st.expander("View 5 Sample Invoice Emails"):

    for index, email in enumerate(sample_emails, start=1):

        st.subheader(f"Sample Email {index}")
        st.code(email, language="text")


# Email input

with st.form("invoice_form"):

    email_input = st.text_area(
        "Paste Invoice Email Here",
        height=220,
        placeholder="Copy and paste your invoice email here..."
    )

    submitted = st.form_submit_button(
        "Extract Invoice Details",
        use_container_width=True
    )


# ---------------------------------
# PROCESS EMAIL
# ---------------------------------

if "email_count" not in st.session_state:
    st.session_state.email_count = 0

if "results" not in st.session_state:
    st.session_state.results = []

if submitted:

    if email_input.strip():

        extracted_data = extract_invoice_data(email_input)

        st.session_state.email_count += 1

        save_to_log(
            st.session_state.email_count,
            extracted_data
        )

        st.session_state.results.append(extracted_data)

        st.success("Invoice details extracted and saved successfully!")

    else:

        st.warning("Please paste an invoice email first.")


# ---------------------------------
# DISPLAY EXTRACTION RESULT
# ---------------------------------

if st.session_state.results:

    st.divider()

    st.subheader("Latest Extraction Result")

    latest_result = st.session_state.results[-1]

    col1, col2, col3 = st.columns(3)

    col1.metric("Customer Name", latest_result["Name"])
    col2.metric("Payment", latest_result["Payment"])
    col3.metric("Date", latest_result["Date"])

    st.subheader("Processing Summary")

    st.write(
        f"Total emails processed in this session: "
        f"{st.session_state.email_count}"
    )

    st.success("Results are stored in log.md")

    with st.expander("View All Session Results"):

        for index, result in enumerate(
            st.session_state.results, start=1
        ):

            st.write(f"### Email {index}")
            st.json(result)
