select 
count(*) as total_months,
sum(transaction_volume_mn) as total_transaction_volume_mn,
sum(transaction_value_cr) as total_transaction_value_cr,
round(avg(transaction_volume_mn),2) as avg_monthly_volumne_mn,
round(avg(transaction_value_cr),2) as avg_monthly_value_cr,
max(transaction_volume_mn) as highest_monthly_volume_mn,
max(transaction_value_cr) as highest_monthly_valur_cr
from `indian-upi-analytics.upi_analytics.upi_monthly_transactions`

