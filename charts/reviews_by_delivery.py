import duckdb 
import matplotlib.pyplot as plt

con = duckdb.connect("olist.duckdb", read_only=True)
rows = con.sql("""
    with delivered as (
        select
            review_score,
            date_diff('day', cast(estimated_delivery_at as date), cast(delivered_at as date)) as days_late
        from fct_orders
        where is_late is not null
    )
    select
        case
            when days_late <= 0 then '1. On time'
            when days_late <= 3 then '2. 1-3 days late'
            when days_late <= 7 then '3. 4-7 days late'
            else '4. More than 7 days late'
        end as delivery_group,
        round(avg(review_score), 2) as average_score
    from delivered
    group by delivery_group
    order by delivery_group
""").fetchall()

groups = [row[0][3:] for row in rows]
scores = [row[1] for row in rows]

fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.bar(groups, scores, color=["#9AA5B1", "#E8A87C", "#D9734E", "#B23A2E"])
ax.bar_label(bars, fmt="%.2f", padding=3)
ax.set_title("Review scores drop from 4.3 to 1.7 as deliveries get later", loc="left", fontweight="bold")
ax.set_ylabel("Average review score (1 to 5)")
ax.set_ylim(0, 5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("charts/reviews_by_delivery.png", dpi=200)
print("Saved charts/reviews_by_delivery.png")