with delivered as (
    select
        review_score,
        date_diff('day', cast(estimated_delivery_at as date), cast(delivered_at as date)) as days_late
    from {{ ref('fct_orders') }}
    where is_late is not null
)

select
    case
        when days_late <= 0 then '1. On time'
        when days_late <= 3 then '2. 1-3 days late'
        when days_late <= 7 then '3. 4-7 days late'
        else '4. More than 7 days late'
    end as delivery_group,
    count(*) as orders,
    round(avg(review_score), 2) as average_score
from delivered
group by delivery_group
order by delivery_group