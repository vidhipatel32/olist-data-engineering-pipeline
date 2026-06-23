# Data Understanding

## Dataset

Brazilian E-Commerce Public Dataset by Olist.

The dataset contains e-commerce order data from Brazil, including customers, orders, products, sellers, payments, reviews, and geolocation information.

## Raw Files

- olist_customers_dataset.csv: customer information
- olist_geolocation_dataset.csv: customer and seller location reference data
- olist_orders_dataset.csv: order status and order timestamps
- olist_order_items_dataset.csv: products and sellers linked to each order
- olist_order_payments_dataset.csv: payment method and payment value
- olist_order_reviews_dataset.csv: customer reviews and review scores
- olist_products_dataset.csv: product category and product dimensions
- olist_sellers_dataset.csv: seller information
- product_category_name_translation.csv: Portuguese to English product category translation

## Data Quality Findings

- Geolocation data contains duplicate rows.
- Some orders have missing approval or delivery dates.
- Review comment fields contain many missing values because not all customers leave written comments.
- Some products have missing category and dimension values.
- Customer, seller, payment, and order item tables have no missing values in the initial check.

## Next Step

Load the raw CSV files into PostgreSQL staging tables.

# Database Notes

## PostgreSQL Setup

PostgreSQL is running in Docker using the `postgres:16` image.

Database connection details:

- Host: localhost
- Port: 5432
- Database: olist_db
- User: olist_user
- Password: olist_password

## Schemas

### raw

The `raw` schema stores the original CSV data loaded from Kaggle.

Current raw tables:

- raw.olist_customers_dataset
- raw.olist_geolocation_dataset
- raw.olist_order_items_dataset
- raw.olist_order_payments_dataset
- raw.olist_order_reviews_dataset
- raw.olist_orders_dataset
- raw.olist_products_dataset
- raw.olist_sellers_dataset
- raw.product_category_name_translation

## Verification

The raw order table was verified:

```sql
SELECT COUNT(*) FROM raw.olist_orders_dataset;


# dbt Notes

## Purpose of dbt

dbt is used to transform raw database tables into clean analytics-ready models using SQL.

In this project, dbt reads from the `raw` schema and creates cleaned views in the `staging` schema.

## Source Layer

The raw source tables are defined in:

```text
models/staging/sources.yml

## Final Analytics Models

The project includes three final analytics models.

### customer_order_summary

Business question:

Which customers placed orders, how many orders did they place, and how much did they spend?

Model inputs:

- staging.stg_customers
- staging.stg_orders
- staging.stg_payments

Key metrics:

- total_orders
- total_payment_value
- first_order_date
- latest_order_date

### sales_by_category

Business question:

Which product categories generated the most revenue?

Model inputs:

- staging.stg_order_items
- staging.stg_products
- raw.product_category_name_translation

Key metrics:

- total_orders
- total_items_sold
- total_product_revenue
- total_freight_value
- total_revenue

### seller_performance

Business question:

Which sellers generated the most revenue and sold the most items?

Model inputs:

- staging.stg_sellers
- staging.stg_order_items

Key metrics:

- total_orders
- total_items_sold
- total_product_revenue
- total_freight_value
- total_revenue
- average_item_price

## dbt Tests

dbt tests were added in:

```text
models/staging/schema.yml