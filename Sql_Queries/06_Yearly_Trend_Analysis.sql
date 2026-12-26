select 
extract(year from month) as year,
round(sum(transaction_volume_mn),2) as yearly_volume,
round(sum(transaction_value_cr),2) as yearly_value
from `indian-upi-analytics.upi_analytics.upi_monthly_transactions`
group by year