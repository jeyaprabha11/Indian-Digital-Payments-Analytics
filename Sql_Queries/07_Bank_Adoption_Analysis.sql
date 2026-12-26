select
month,
banks_live,
banks_live- lag(banks_live) over(order by month) as new_banks
from `indian-upi-analytics.upi_analytics.upi_monthly_transactions`
order by month