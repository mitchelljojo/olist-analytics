select 
    customer_unique_id, 
    min(purchased_at) as first_order_date, 
    count(*) as total_orders,
    count(*) filter(where is_late is not null) as delivered_orders,
    count(*) filter(where is_late is not null) >1 as is_repeat_customer
from {{ ref('fct_orders')}}
group by customer_unique_id