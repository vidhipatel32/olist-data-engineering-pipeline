with customer_orders as (

    select
        c.customer_unique_id,
        c.customer_city,
        c.customer_state,
        o.order_id,
        o.order_status,
        o.order_purchase_timestamp,
        p.payment_value

    from {{ ref('stg_customers') }} as c

    left join {{ ref('stg_orders') }} as o
        on c.customer_id = o.customer_id

    left join {{ ref('stg_payments') }} as p
        on o.order_id = p.order_id
)

select
    customer_unique_id,
    customer_city,
    customer_state,
    count(distinct order_id) as total_orders,
    sum(payment_value) as total_payment_value,
    min(order_purchase_timestamp) as first_order_date,
    max(order_purchase_timestamp) as latest_order_date

from customer_orders

group by
    customer_unique_id,
    customer_city,
    customer_state