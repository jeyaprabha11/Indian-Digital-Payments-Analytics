from google import genai
from google.cloud import bigquery
import os

# gemini api connection
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Bigquery table information
table_schema = """
Project: indian-upi-analytics
Dataset: upi_analytics
Table: upi_monthly_transactions

Columns:
1. month - DATE
2. banks_live - INTEGER
3. transaction_volume_mn - FLOAT
4. transaction_value_cr - FLOAT
"""

# send table structure to gemini
question = input("Ask your UPI data question: ")
if not question.strip():
    print("Please enter a question.")
    exit()

prompt = f"""
You are a BigQuery SQL expert.

Table structure:
{table_schema}

User question:
{question}

Rules:
- Generate SQL using BigQuery syntax.
- Use only the table provided above.
- Use exact column names.
- Generate read-only SELECT queries.
- Do not generate INSERT, UPDATE, DELETE or DROP statements.
- Return only SQL code without markdown.
- When asking for the highest or lowest value, include both the relevant category/date column and the numeric value in SELECT.
"""
try:
    response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
    )
    print(response.text)
except Exception as  e:
    print("Gemini API Error:",e)
    exit()



# connect to bigquery
try:
    bg_client=bigquery.Client(project='indian-upi-analytics')
    #execute generated sql query
    sql=response.text.strip()
    if not sql:
        print("Gemini didn't generate SQL.")
        exit()
    query_job=bg_client.query(sql)
    results=query_job.result()
except Exception as e:
    print("BigQuery Error:",e)
    exit()

# # display results

# print("\n query results:")

# for row in results:
#     print(dict(row))

# store query results
data=[]
for row in results:
    data.append(dict(row))

if not data:
    print("No records found for your question.")
    exit()


print("\n query results:")

for row in data:
    print(row)

# Generate Business Insights 


insight_prompt = f"""
You are an experienced Data Analyst.

User Question:
{question}

BigQuery Results:
{data}

Analyze the results and explain them in simple business language.

Provide the following:

1. Key Findings:
   Identify the important results.

2. Business Insights:
   Explain what the results indicate.

3. Comparison:
   Compare values if multiple periods or categories are available.

4. Conclusion:
   Summarize the main finding.

Rules:
- Use only the provided query results.
- Do not invent facts or numbers.
- Do not assume reasons for increases or decreases.
- Calculate percentage changes only when data is available.
"""
try:
    insight_response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=insight_prompt
    )
    if not insight_response.text:
        print("Gemini could not generate business insights.")
    else:
        print("\n Business Insights:")
        print(insight_response.text)

except Exception as e:
    print("Business Insights API Error:", e)

