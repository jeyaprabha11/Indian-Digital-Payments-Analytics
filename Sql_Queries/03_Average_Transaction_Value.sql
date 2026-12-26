select
round(
  safe_divide(
    sum(transaction_value_cr)*10,
    sum(transaction_volume_mn)
  ),2
)as average_transaction_value
from `indian-upi-analytics.upi_analytics.upi_monthly_transactions`