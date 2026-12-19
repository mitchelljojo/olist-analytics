select
    orders.order_id,
    customers.customer_unique_id,
    orders.order_status,
    orders.purchased_at,
    orders.delivered_at,
    orders.estimated_delivery_at,
    reviews.review_score,
    case
        when orders.order_status != 'delivered' or orders.delivered_at is null then null
        when cast(orders.delivered_at as date) > cast(orders.estimated_delivery_at as date) then true
        else false
    end as is_late
from {{ ref('stg_orders') }} as orders
left join {{ ref('stg_customers') }} as customers
    on orders.customer_id = customers.customer_id
left join {{ ref('int_order_latest_review') }} as reviews
    on orders.order_id = reviews.order_id