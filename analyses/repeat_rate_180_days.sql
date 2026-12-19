with ranked as (
    select
        customer_unique_id,
        is_late,
        purchased_at,
        row_number() over (
            partition by customer_unique_id
            order by purchased_at, order_id
        ) as order_number,
        lead(purchased_at) over (
            partition by customer_unique_id
            order by purchased_at, order_id
        ) as next_order_at
    from {{ ref('fct_orders') }}
    where is_late is not null
)

select
    is_late as first_order_late,
    count(*) as customers,
    count(*) filter (where next_order_at <= purchased_at + interval 180 day) as repeat_customers,
    round(100.0 * count(*) filter (where next_order_at <= purchased_at + interval 180 day) / count(*), 2) as repeat_rate
from ranked
where order_number = 1
    and purchased_at < '2018-03-01'
group by is_late
order by first_order_late