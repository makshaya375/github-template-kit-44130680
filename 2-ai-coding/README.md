# 2-ai-coding

# AI-Based Invoice Email Data Extraction

## Project Overview

This project extracts important information from invoice emails using Python and Streamlit.

It automatically identifies three important details:

- Customer Name
- Payment Amount
- Invoice / Payment Date

## Features

- Five built-in sample invoice emails.
- One-by-one email input.
- Automatic data extraction.
- Streamlit-based user interface.
- Automatic result storage in log.md.
- Processing summary for extracted emails.

## Technologies Used

- Python
- Streamlit
- Regular Expressions (RegEx)
- Markdown

## Project Structure

Invoice-Email-Extraction/
|
|-- app.py
|-- log.md
|-- README.md
|-- streamlit_app.png

## Installation

Install Python and VS Code.

Install Streamlit:

pip install streamlit

## Run the Application

Open the project folder in VS Code.

Run the following command in the terminal:

streamlit run app.py

The application will open in your browser.

## Working Process

1. Open the Streamlit application.
2. Copy one sample invoice email.
3. Paste it into the input box.
4. Click Extract Invoice Details.
5. View the extracted Name, Payment and Date.
6. Check log.md for the saved result.
7. Repeat the process for the remaining emails.

## Application Screenshot

![Streamlit Application](streamlit_app.png)

## Output

The extracted invoice details are automatically saved in log.md.

## Author

Akshaya M
