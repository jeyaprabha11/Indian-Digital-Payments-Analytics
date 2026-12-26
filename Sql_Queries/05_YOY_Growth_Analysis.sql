with yearly_comparision as (
  select 
  month,
  transaction_volume_mn,
  transaction_value_cr,
  lag(transaction_volume_mn,12) over(order by month) as previous_year_volume,
  lag(transaction_value_cr,12) over(order by month) as previous_year_value
  from `indian-upi-analytics.upi_analytics.upi_monthly_transactions`
)

select month,
transaction_volume_mn,
round(
  safe_divide(
    transaction_volume_mn - previous_year_volume,
    previous_year_volume
  )*100,2
)as volume_growth,
transaction_value_cr,
round(
  safe_divide(
    transaction_value_cr - previous_year_value,
    previous_year_value
  )*100,2
) as value_growth
from yearly_comparision
order by month