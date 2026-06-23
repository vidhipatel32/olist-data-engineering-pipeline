with sellers as (

    select
        seller_id,
        seller_city,
        seller_state

    from {{ ref('stg_sellers') }}
),

order_items as (

    select
        order_id,
        order_item_id,
        product_id,
        seller_id,
        price,
        freight_value

    from {{ ref('stg_order_items') }}
)

select
    s.seller_id,
    s.seller_city,
    s.seller_state,
    count(distinct oi.order_id) as total_orders,
    count(*) as total_items_sold,
    sum(oi.price) as total_product_revenue,
    sum(oi.freight_value) as total_freight_value,
    sum(oi.price + oi.freight_value) as total_revenue,
    avg(oi.price) as average_item_price

from sellers as s

left join order_items as oi
    on s.seller_id = oi.seller_id

group by
    s.seller_id,
    s.seller_city,
    s.seller_state

order by
    total_revenue desc
    