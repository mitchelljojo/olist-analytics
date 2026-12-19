select
    is_late,
    count(*) as orders,
    round(avg(review_score), 2) as average_score
from {{ ref('fct_orders') }}
group by is_late