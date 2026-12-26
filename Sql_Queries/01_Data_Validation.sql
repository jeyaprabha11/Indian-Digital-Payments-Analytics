# SELECT * FROM `indian-upi-analytics.upi_analytics.upi_monthly_transactions` LIMIT 10
# Validate the complete table
select 
count (*) as total_records,
countif(month is null) as missing_month,
countif(banks_live is null) as missing_banks,
countif(transaction_volume_mn is null) as missing_volume,
countif(transaction_value_cr is null) as missing_value,
count( distinct month) as unique_month
from `indian-upi-analytics.upi_analytics.upi_monthly_transactions`