# Indian Digital Payments Analytics – AI-Powered Analytics

## Project Overview
This project analyzes Indian UPI (Unified Payments Interface) transaction data using Python, SQL, Google BigQuery, and Power BI. It explores transaction volume, transaction value, banking participation, and monthly and yearly growth trends.

The project also integrates Google's Gemini API to convert natural-language questions into SQL queries and generate business insights from BigQuery results.

## Tools & Technologies
- **Python:** Pandas, OpenPyXL
- **SQL:** GoogleSQL (BigQuery)
- **Cloud:** Google Cloud Storage, Google BigQuery
- **Visualization:** Power BI
- **AI Integration:** Gemini API
- **Version Control:** Git, GitHub

## Project Workflow
1. Collected monthly UPI transaction data from NPCI.
2. Cleaned and combined Excel datasets using Python and Pandas.
3. Stored analytical data in Google Cloud Storage and BigQuery.
4. Performed SQL analysis to identify transaction performance, average transaction value, monthly growth, yearly growth, and bank adoption trends.
5. Developed an interactive Power BI dashboard.
6. Integrated Gemini API with Python and BigQuery to generate SQL queries from natural-language questions and provide business insights.

## Repository Structure
- `python/` – Python data extraction and cleaning script.
- `Sql_Queries/` – SQL queries for data validation and analysis.
- `Cleaned_Files/` – Cleaned UPI transaction dataset.
- `Power BI/` – Power BI dashboard file and dashboard screenshot.
- `AI_Integration/` – Gemini-powered natural-language-to-SQL integration.

## Key Analysis Areas
- UPI transaction volume and transaction value.
- Average transaction value.
- Month-over-month (MoM) growth.
- Year-over-year (YoY) growth.
- Yearly transaction trends.
- Bank participation and adoption.

## AI-Powered SQL Analysis
The Gemini integration allows users to ask questions in natural language. Gemini generates BigQuery SQL queries, Python executes them, and the results are used to generate business insights.

Example questions:
- What is the total UPI transaction volume?
- Which month recorded the highest transaction value?
- Compare transaction value between two months.
- What is the year-over-year growth?

## Dashboard Preview
![Indian Digital Payments Analytics Dashboard](Power%20BI/Indian%20Digital%20Payments%20Analytics%20Dashboard.jpeg)

## Data Source
NPCI – National Payments Corporation of India  

## Project Outcome
This project demonstrates practical skills in data extraction, data cleaning, SQL analysis, cloud data warehousing, business intelligence reporting, and AI-assisted analytics.
