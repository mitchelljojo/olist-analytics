with ranked as (
    select
        order_id,
        review_score,
        row_number() over (
            partition by order_id
            order by review_created_at desc, review_answered_at desc, review_id
        ) as review_number
    from {{ ref('stg_order_reviews') }}
)
select
    order_id,
    review_score
from ranked
where review_number = 1