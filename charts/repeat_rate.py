import duckdb
import matplotlib.pyplot as plt

con = duckdb.connect("olist.duckdb", read_only=True)
rows = con.sql("""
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
        from fct_orders
        where is_late is not null
    )
    select
        is_late,
        count(*) as customers,
        count(*) filter (where next_order_at <= purchased_at + interval 180 day) as repeat_customers
    from ranked
    where order_number = 1
        and purchased_at < '2018-03-01'
    group by is_late
    order by is_late
""").fetchall()

groups = ["First order on time", "First order late"]
rates = [100 * row[2] / row[1] for row in rows]
# 95% confidence interval for each rate
errors = [1.96 * (r * (100 - r) / row[1]) ** 0.5 for r, row in zip(rates, rows)]
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.bar(groups, rates, yerr=errors, capsize=8, width=0.5, color=["#9AA5B1", "#D9734E"])
for i, rate in enumerate(rates):
    ax.text(i, rate / 2, f"{rate:.2f}%", ha="center", fontsize=13, fontweight="bold")
ax.set_title("No clear evidence that late delivery reduces repeat orders", loc="left", fontweight="bold")
ax.set_ylabel("Came back within 180 days (%)")
ax.set_ylim(0, 5)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("charts/repeat_rate.png", dpi=200)
print("Saved charts/repeat_rate.png")