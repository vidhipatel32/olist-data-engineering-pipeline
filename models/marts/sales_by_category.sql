with order_items as (

    select
        order_id,
        product_id,
        price,
        freight_value

    from {{ ref('stg_order_items') }}
),

products as (

    select
        product_id,
        product_category_name

    from {{ ref('stg_products') }}
),

category_translation as (

    select
        product_category_name,
        product_category_name_english

    from {{ source('raw', 'product_category_name_translation') }}
)

select
    coalesce(t.product_category_name_english, p.product_category_name, 'unknown') as product_category,
    count(distinct oi.order_id) as total_orders,
    count(*) as total_items_sold,
    sum(oi.price) as total_product_revenue,
    sum(oi.freight_value) as total_freight_value,
    sum(oi.price + oi.freight_value) as total_revenue

from order_items as oi

left join products as p
    on oi.product_id = p.product_id

left join category_translation as t
    on p.product_category_name = t.product_category_name

group by
    coalesce(t.product_category_name_english, p.product_category_name, 'unknown')

order by
    total_revenue desc