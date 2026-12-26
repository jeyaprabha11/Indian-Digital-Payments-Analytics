with monthly_growth as (
  select
  month,
  transaction_volume_mn,
  transaction_value_cr,
  lag(transaction_volume_mn) over(order by month) as previous_month_volume,
  lag(transaction_value_cr) over (order by month) as previous_month_value
from `indian-upi-analytics.upi_analytics.upi_monthly_transactions`
)

select 
month,
transaction_volume_mn,
round(
  safe_divide(
    transaction_volume_mn-previous_month_volume,
    previous_month_volume


  )*100,2
) as volume_growth,
transaction_value_cr,
round(
  safe_divide(
    transaction_value_cr - previous_month_value,
    previous_month_value
  )*100,2
)as value_growth
from monthly_growth
order by month
