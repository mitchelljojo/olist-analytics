# Do late deliveries hurt an online shop?

I used 99,441 orders from Olist, a Brazilian online marketplace, to see if late deliveries are linked to worse reviews and fewer repeat orders.

## What I found

Later deliveries have lower review scores. Orders more than 7 days late score 1.70 out of 5 on average, compared with 4.29 for on-time orders.

![Review scores by delivery group](charts/reviews_by_delivery.png)

I found no clear evidence that a late first order reduces repeat orders. Within 180 days, 3.14% of customers came back after an on-time first order, compared with 2.64% after a late one. This gap is small and could be due to chance.

![Repeat rate by first delivery](charts/repeat_rate.png)

## What I recommend

Start with orders more than 7 days late. They are 44% of all late orders and have the lowest scores. Aim to deliver them on time, or at most 3 days late, because scores fall sharply after that.

## What this can't prove

This data shows a link, not a cause. The seller, product type or distance could affect both delivery and reviews.

## How I built it

Raw CSV files → staging → intermediate → marts, with dbt and DuckDB.

- `fct_orders`: one row per order
- `dim_customers`: one row per real customer
- 15 tests check for duplicate and missing IDs

## Choices I made

- **Late** means delivered after the promised date. I compare days, not hours.
- I keep only the latest review for each order, so orders are not counted twice.
- Everyone gets the same 180 days to come back, so newer customers are compared fairly.

## Run it

1. Install [uv](https://docs.astral.sh/uv/), then run `uv sync`
2. Download "Brazilian E-Commerce Public Dataset by Olist" from Kaggle and put the CSV files in `data/raw/`
3. Run `uv run dbt build`
