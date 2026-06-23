# Olist E-Commerce Data Engineering Pipeline - Revision Notes

## 1. Project Definition

This project builds an end-to-end data engineering pipeline using the Brazilian E-Commerce Public Dataset by Olist.

The main goal is:

```text
Take raw e-commerce CSV files,
load them into PostgreSQL,
clean and model them with dbt,
create final business analytics tables,
and document the whole process like a job-ready portfolio project.
```

This is useful for junior data engineering or analytics engineering roles because it shows practical skills in:

- Python
- pandas
- SQL
- PostgreSQL
- Docker
- dbt
- data quality testing
- data modelling
- documentation

## 2. Why We Follow This Specific Path

We follow this path:

```text
Kaggle CSV files
-> Python inspection
-> Python data quality checks
-> Docker PostgreSQL
-> raw database schema
-> dbt staging views
-> dbt final analytics tables
-> dbt tests
-> documentation
```

We use this flow because it matches how many real data projects work.

In a company, data is not usually cleaned directly in Excel. A professional workflow separates the project into layers:

```text
raw = original data
staging = cleaned and standardized data
marts = business-ready analytics data
```

This separation is important because:

- raw data stays unchanged
- cleaning logic is clear
- business tables are easier to query
- testing becomes easier
- other people can understand the pipeline

## 3. Project Architecture

Current architecture:

```text
data/raw CSV files
   -> Python scripts
   -> PostgreSQL raw schema
   -> dbt staging models
   -> dbt mart models
```

Simple explanation:

```text
CSV files = source data
Python = reads, checks, and loads files
PostgreSQL = stores data in database tables
dbt = transforms raw data using SQL
SQL = queries and builds analytics logic
Docker = runs PostgreSQL without manual installation
```

## 4. Project Folder Structure

The project structure is:

```text
Olist E-Commerce Data Engineering Pipeline...

data/
  raw/
    olist_customers_dataset.csv
    olist_geolocation_dataset.csv
    olist_order_items_dataset.csv
    olist_order_payments_dataset.csv
    olist_order_reviews_dataset.csv
    olist_orders_dataset.csv
    olist_products_dataset.csv
    olist_sellers_dataset.csv
    product_category_name_translation.csv

scripts/
  inspect_raw_data.py
  check_data_quality.py
  load_raw_to_postgres.py

models/
  staging/
    sources.yml
    schema.yml
    stg_orders.sql
    stg_customers.sql
    stg_order_items.sql
    stg_payments.sql
    stg_products.sql
    stg_sellers.sql
    stg_reviews.sql

  marts/
    customer_order_summary.sql
    sales_by_category.sql
    seller_performance.sql

docker-compose.yml
dbt_project.yml
README.md
DATA_UNDERSTANDING.md
DBT_NOTES.md
DATABASE_NOTES.md
PROJECT_REVISION_NOTES.md
```

## 5. Dataset Understanding

Dataset name:

```text
Brazilian E-Commerce Public Dataset by Olist
```

This dataset contains Brazilian e-commerce order information.

Important files:

```text
olist_customers_dataset.csv
```

Customer information such as customer ID, unique customer ID, city, state, and zip code prefix.

```text
olist_orders_dataset.csv
```

Order-level information such as order ID, customer ID, order status, purchase timestamp, approval date, delivery date, and estimated delivery date.

```text
olist_order_items_dataset.csv
```

Item-level information. One order can have multiple order items. It includes product ID, seller ID, price, freight value, and shipping limit date.

```text
olist_order_payments_dataset.csv
```

Payment information such as payment type, payment installments, and payment value.

```text
olist_order_reviews_dataset.csv
```

Customer reviews, review scores, review comments, and review dates.

```text
olist_products_dataset.csv
```

Product information such as category, product dimensions, weight, and description length.

```text
olist_sellers_dataset.csv
```

Seller information such as seller ID, city, state, and zip code prefix.

```text
product_category_name_translation.csv
```

Portuguese to English translation for product categories.

```text
olist_geolocation_dataset.csv
```

Geolocation data. This table is very large and contains duplicate rows. We have not used it in marts yet.

## 6. Step 1 - Inspect Raw Data With Python

We created:

```text
scripts/inspect_raw_data.py
```

Purpose:

```text
Check how many CSV files exist,
read each file,
print row count,
print column count,
and show column names.
```

Important code concepts:

```python
from pathlib import Path
```

`Path` helps Python work with folders and file paths.

```python
import pandas as pd
```

`pandas` is a Python library used to read and analyze tabular data.

```python
RAW_DATA_PATH = Path("data/raw")
```

This tells Python where the raw CSV files are stored.

```python
csv_files = list(RAW_DATA_PATH.glob("*.csv"))
```

This finds every file ending with `.csv` inside `data/raw`.

```python
df = pd.read_csv(file_path)
```

This reads one CSV file into a pandas DataFrame.

```python
df.shape[0]
```

Number of rows.

```python
df.shape[1]
```

Number of columns.

```python
list(df.columns)
```

Column names.

Command used:

```powershell
python scripts/inspect_raw_data.py
```

Meaning:

```text
Run the Python file located inside the scripts folder.
```

Result:

```text
Found 9 CSV files
```

Important row counts:

```text
olist_orders_dataset.csv = 99441 rows
olist_customers_dataset.csv = 99441 rows
olist_geolocation_dataset.csv = 1000163 rows
olist_order_items_dataset.csv = 112650 rows
```

## 7. Step 2 - Check Data Quality

We created:

```text
scripts/check_data_quality.py
```

Purpose:

```text
Check duplicates,
missing values,
and data types for each CSV file.
```

Important code:

```python
df.duplicated().sum()
```

Counts duplicate rows.

```python
df.isnull().sum()
```

Counts missing values per column.

```python
df.dtypes
```

Shows data type for each column.

Command used:

```powershell
python scripts/check_data_quality.py
```

Main findings:

```text
olist_geolocation_dataset.csv has 261831 duplicate rows.
olist_orders_dataset.csv has missing approval and delivery dates.
olist_order_reviews_dataset.csv has many missing review comments.
olist_products_dataset.csv has some missing category and dimension values.
Most other tables are clean in the initial check.
```

Why missing values are not always bad:

```text
Review comments can be missing because customers may give a score but not write text.
Delivery dates can be missing for canceled or unavailable orders.
Product dimensions can be missing due to incomplete product information.
```

## 8. Step 3 - Run PostgreSQL With Docker

We use Docker because it lets us run PostgreSQL without installing and configuring PostgreSQL manually on Windows.

Docker concept:

```text
Docker runs software inside containers.
A container is an isolated environment for one service.
```

In this project:

```text
Docker runs PostgreSQL for us.
```

Command:

```powershell
docker --version
```

Meaning:

```text
Check whether Docker is installed.
```

Command:

```powershell
docker ps
```

Meaning:

```text
Show currently running Docker containers.
```

If Docker Desktop is not running, `docker ps` gives an error. After opening Docker Desktop, `docker ps` works.

## 9. docker-compose.yml Explained

We created:

```text
docker-compose.yml
```

Content:

```yaml
services:
  postgres:
    image: postgres:16
    container_name: olist_postgres
    environment:
      POSTGRES_USER: olist_user
      POSTGRES_PASSWORD: olist_password
      POSTGRES_DB: olist_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

Line-by-line meaning:

```yaml
services:
```

List the services this project needs.

```yaml
postgres:
```

Create one service named `postgres`.

```yaml
image: postgres:16
```

Use PostgreSQL version 16 from Docker Hub.

```yaml
container_name: olist_postgres
```

Name the container `olist_postgres`.

```yaml
POSTGRES_USER: olist_user
POSTGRES_PASSWORD: olist_password
POSTGRES_DB: olist_db
```

Create the PostgreSQL user, password, and database.

```yaml
ports:
  - "5432:5432"
```

Connect your laptop's port 5432 to the container's PostgreSQL port 5432.

```yaml
volumes:
  - postgres_data:/var/lib/postgresql/data
```

Save database data permanently in a Docker volume.

Command:

```powershell
docker compose up -d
```

Meaning:

```text
Read docker-compose.yml and start the services in the background.
```

`-d` means detached mode, so the service runs in the background.

Important successful output:

```text
Container olist_postgres Started
```

## 10. Connect To PostgreSQL

Command:

```powershell
docker exec -it olist_postgres psql -U olist_user -d olist_db
```

Meaning:

```text
docker exec = run a command inside a running container
-it = interactive terminal mode
olist_postgres = container name
psql = PostgreSQL command-line tool
-U olist_user = connect as this user
-d olist_db = connect to this database
```

Successful prompt:

```text
olist_db=#
```

This means you are inside PostgreSQL.

Important rule:

```text
PowerShell prompt starts with PS
PostgreSQL prompt looks like olist_db=#
```

Commands like `python`, `docker`, and `dbt` run in PowerShell.

Commands like `SELECT`, `\dt`, `\dv`, and `\q` run inside PostgreSQL.

Exit PostgreSQL:

```sql
\q
```

## 11. PostgreSQL Schema

We created a schema:

```sql
CREATE SCHEMA IF NOT EXISTS raw;
```

Command from PowerShell:

```powershell
docker exec -it olist_postgres psql -U olist_user -d olist_db -c "CREATE SCHEMA IF NOT EXISTS raw;"
```

Meaning:

```text
Run one SQL command inside PostgreSQL from PowerShell.
```

What is a schema?

```text
A schema is like a folder inside a database.
```

Current structure:

```text
olist_db
  raw
  staging
```

We use `raw` for original loaded CSV tables.

We use `staging` for cleaned dbt models and current mart tables.

## 12. Load CSV Files Into PostgreSQL

We created:

```text
scripts/load_raw_to_postgres.py
```

Purpose:

```text
Read all CSV files from data/raw and load them into PostgreSQL raw schema.
```

Important code:

```python
from sqlalchemy import create_engine, text
```

SQLAlchemy helps Python connect to databases.

```python
DATABASE_URL = "postgresql+psycopg2://olist_user:olist_password@localhost:5432/olist_db"
```

This is the database connection string.

It means:

```text
database type = PostgreSQL
driver = psycopg2
user = olist_user
password = olist_password
host = localhost
port = 5432
database = olist_db
```

```python
engine = create_engine(DATABASE_URL)
```

Create the database connection engine.

```python
connection.execute(text("CREATE SCHEMA IF NOT EXISTS raw;"))
```

Make sure the `raw` schema exists.

```python
df.to_sql(
    name=table_name,
    con=engine,
    schema="raw",
    if_exists="replace",
    index=False,
    chunksize=5000,
    method="multi",
)
```

Meaning:

```text
Load the DataFrame into PostgreSQL.
Create or replace the table.
Do not write pandas index as a database column.
Load data in chunks of 5000 rows.
Insert multiple rows at a time for better performance.
```

Command:

```powershell
python scripts/load_raw_to_postgres.py
```

Successful result:

```text
All CSV files loaded into PostgreSQL successfully.
```

## 13. Verify Raw Tables

Inside PostgreSQL:

```sql
\dt raw.*
```

Meaning:

```text
Show all tables in the raw schema.
```

We saw 9 raw tables.

Count rows:

```sql
SELECT COUNT(*) FROM raw.olist_orders_dataset;
```

Result:

```text
99441
```

This matched the original CSV row count, so the load was successful.

## 14. dbt Setup

dbt means:

```text
data build tool
```

dbt transforms data already inside the database.

Simple idea:

```text
Python loads data.
PostgreSQL stores data.
dbt transforms data using SQL.
```

We had one issue:

```text
Python 3.14 installed dbt-core 2.0.0-alpha.1.
That alpha version did not support PostgreSQL properly.
```

We fixed it by using:

```text
Python 3.12 virtual environment
stable dbt-postgres
```

Virtual environment:

```text
.venv
```

Meaning:

```text
A project-specific Python environment.
It keeps this project's packages separate from global Python packages.
```

Activate environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Successful prompt:

```text
(.venv) PS ...
```

Check Python:

```powershell
python --version
```

Check dbt:

```powershell
dbt --version
```

Check dbt connection:

```powershell
dbt debug
```

Successful result:

```text
All checks passed!
```

## 15. profiles.yml

dbt uses `profiles.yml` to know how to connect to the database.

Location:

```text
C:\Users\vidhi\.dbt\profiles.yml
```

Content:

```yaml
olist_ecommerce:
  target: dev
  outputs:
    dev:
      type: postgres
      host: localhost
      user: olist_user
      password: olist_password
      port: 5432
      dbname: olist_db
      schema: staging
      threads: 4
```

Meaning:

```text
profile name = olist_ecommerce
target = dev
database type = postgres
host = localhost
database = olist_db
schema = staging
threads = 4
```

`threads: 4` means dbt can run up to 4 models at the same time.

## 16. dbt_project.yml

This file tells dbt about the project.

Current content:

```yaml
name: "olist_ecommerce"
version: "1.0.0"
config-version: 2

profile: "olist_ecommerce"

model-paths: ["models"]

models:
  olist_ecommerce:
    staging:
      +materialized: view
    marts:
      +materialized: table
```

Meaning:

```text
name = dbt project name
profile = which database connection to use
model-paths = where SQL model files live
staging models = create as views
marts models = create as tables
```

Important fix:

We removed:

```yaml
+schema: staging
```

because dbt was creating:

```text
staging_staging
```

instead of:

```text
staging
```

## 17. What Is A dbt Model?

A dbt model is a SQL file inside the `models` folder.

Example:

```text
models/staging/stg_orders.sql
```

When you run:

```powershell
dbt run
```

dbt creates a database object from that SQL file.

Because staging is configured as `view`, this file:

```text
models/staging/stg_orders.sql
```

becomes:

```text
staging.stg_orders
```

## 18. dbt Source

We created:

```text
models/staging/sources.yml
```

Purpose:

```text
Tell dbt which raw database tables already exist.
```

Example:

```yaml
sources:
  - name: raw
    schema: raw
    tables:
      - name: olist_orders_dataset
```

Then in SQL:

```sql
from {{ source('raw', 'olist_orders_dataset') }}
```

Meaning:

```text
Read from raw.olist_orders_dataset.
```

`source()` is used for raw/external tables.

## 19. dbt ref()

Example:

```sql
from {{ ref('stg_customers') }}
```

Meaning:

```text
Use another dbt model named stg_customers.
```

`ref()` is used to connect dbt models together.

Difference:

```text
source() = raw table already in database
ref() = dbt model created by dbt
```

## 20. dbt Commands

```powershell
dbt debug
```

Check project config and database connection.

```powershell
dbt ls
```

List dbt objects that dbt can see.

```powershell
dbt run
```

Build dbt models in the database.

```powershell
dbt run --select stg_orders
```

Run only one selected model.

```powershell
dbt test
```

Run data quality tests.

## 21. Staging Models

Staging models clean and standardize raw tables.

### stg_orders

Source:

```text
raw.olist_orders_dataset
```

Purpose:

```text
Clean order timestamps and prepare order data.
```

Important SQL:

```sql
cast(order_purchase_timestamp as timestamp) as order_purchase_timestamp
```

Meaning:

```text
Convert text date into real timestamp type.
```

Why:

```text
Timestamp fields can be used for date calculations later.
```

### stg_customers

Source:

```text
raw.olist_customers_dataset
```

Purpose:

```text
Clean customer city and state text.
```

Important SQL:

```sql
lower(trim(customer_city)) as customer_city
```

Meaning:

```text
Remove extra spaces and convert city to lowercase.
```

```sql
upper(trim(customer_state)) as customer_state
```

Meaning:

```text
Remove extra spaces and convert state code to uppercase.
```

### stg_order_items

Source:

```text
raw.olist_order_items_dataset
```

Purpose:

```text
Clean order item prices, freight values, and shipping date.
```

Important SQL:

```sql
cast(price as numeric(10, 2)) as price
```

Meaning:

```text
Convert price to numeric with 2 decimal places.
```

### stg_payments

Source:

```text
raw.olist_order_payments_dataset
```

Purpose:

```text
Clean payment values.
```

### stg_products

Source:

```text
raw.olist_products_dataset
```

Purpose:

```text
Clean product attributes and rename misspelled columns.
```

Original columns:

```text
product_name_lenght
product_description_lenght
```

Clean names:

```text
product_name_length
product_description_length
```

### stg_sellers

Source:

```text
raw.olist_sellers_dataset
```

Purpose:

```text
Clean seller city and state text.
```

### stg_reviews

Source:

```text
raw.olist_order_reviews_dataset
```

Purpose:

```text
Clean review dates and keep review scores/comments.
```

## 22. Views vs Tables

Staging models are views.

```text
View = saved SQL query.
It does not store a separate copy of all data.
```

Marts are tables.

```text
Table = stored result of a query.
Good for final business outputs.
```

Check tables:

```sql
\dt staging.*
```

Check views:

```sql
\dv staging.*
```

Common mistake:

```text
\dt shows tables only.
dbt staging models are views, so use \dv.
```

## 23. Mart Models

Mart models are final analytics tables.

We created:

```text
models/marts/customer_order_summary.sql
models/marts/sales_by_category.sql
models/marts/seller_performance.sql
```

Important concept:

```text
Before writing a mart query, start with a business question.
```

Then decide:

```text
1. What is the final grain?
2. Which staging models are needed?
3. What joins are needed?
4. What metrics should be calculated?
5. What should the final table answer?
```

`grain` means:

```text
One row represents what?
```

## 24. Mart 1 - Customer Order Summary

Business question:

```text
For each customer, how many orders did they place and how much did they spend?
```

Final grain:

```text
One row per customer_unique_id, city, and state.
```

Inputs:

```text
stg_customers
stg_orders
stg_payments
```

Important SQL logic:

```sql
left join {{ ref('stg_orders') }} as o
    on c.customer_id = o.customer_id
```

Meaning:

```text
Connect customers to their orders.
```

```sql
left join {{ ref('stg_payments') }} as p
    on o.order_id = p.order_id
```

Meaning:

```text
Connect orders to their payments.
```

Metrics:

```sql
count(distinct order_id) as total_orders
```

Count each order once.

```sql
sum(payment_value) as total_payment_value
```

Total money paid by the customer.

```sql
min(order_purchase_timestamp) as first_order_date
```

First order date.

```sql
max(order_purchase_timestamp) as latest_order_date
```

Latest order date.

Result:

```text
staging.customer_order_summary
```

Rows created:

```text
96219
```

## 25. Mart 2 - Sales By Category

Business question:

```text
Which product categories generated the most revenue?
```

Final grain:

```text
One row per product category.
```

Inputs:

```text
stg_order_items
stg_products
raw.product_category_name_translation
```

Important SQL:

```sql
coalesce(t.product_category_name_english, p.product_category_name, 'unknown') as product_category
```

Meaning:

```text
Use English category name if available.
If not, use original category name.
If both are missing, use 'unknown'.
```

Metrics:

```sql
count(distinct oi.order_id) as total_orders
```

Number of orders for that category.

```sql
count(*) as total_items_sold
```

Number of item rows sold.

```sql
sum(oi.price) as total_product_revenue
```

Total product price revenue.

```sql
sum(oi.freight_value) as total_freight_value
```

Total freight value.

```sql
sum(oi.price + oi.freight_value) as total_revenue
```

Product revenue plus freight.

Result:

```text
staging.sales_by_category
```

Rows created:

```text
74
```

## 26. Mart 3 - Seller Performance

Business question:

```text
Which sellers generated the most revenue and sold the most items?
```

Final grain:

```text
One row per seller.
```

Inputs:

```text
stg_sellers
stg_order_items
```

Metrics:

```text
total_orders
total_items_sold
total_product_revenue
total_freight_value
total_revenue
average_item_price
```

Important SQL:

```sql
avg(oi.price) as average_item_price
```

Meaning:

```text
Average price of items sold by each seller.
```

Result:

```text
staging.seller_performance
```

## 27. SQL Concepts Used

```sql
select
```

Choose columns.

```sql
from
```

Choose the main table.

```sql
left join
```

Keep all rows from the left table and add matching rows from the right table.

```sql
on
```

Define how two tables connect.

```sql
where
```

Filter rows. We did not use much filtering yet.

```sql
group by
```

Group rows so we can calculate summary metrics.

```sql
order by
```

Sort the result.

```sql
count(*)
```

Count rows.

```sql
count(distinct column_name)
```

Count unique values.

```sql
sum(column_name)
```

Add values.

```sql
avg(column_name)
```

Average values.

```sql
min(column_name)
```

Smallest or earliest value.

```sql
max(column_name)
```

Largest or latest value.

```sql
cast(value as type)
```

Convert data type.

```sql
trim(value)
```

Remove extra spaces.

```sql
lower(value)
```

Convert text to lowercase.

```sql
upper(value)
```

Convert text to uppercase.

```sql
coalesce(a, b, c)
```

Return the first non-null value.

## 28. How We Write Queries

When writing an analytics query, follow this thinking process:

```text
1. Define the business question.
2. Define the grain.
3. Choose required tables.
4. Identify join keys.
5. Select useful columns.
6. Clean or cast fields if needed.
7. Aggregate metrics.
8. Group by dimension columns.
9. Order by important metric.
10. Test the output.
```

Example:

Business question:

```text
Which product categories generated the most revenue?
```

Grain:

```text
One row per product category.
```

Tables:

```text
order_items -> products -> category translation
```

Join keys:

```text
order_items.product_id = products.product_id
products.product_category_name = translation.product_category_name
```

Metrics:

```text
total_orders
total_items_sold
total_revenue
```

## 29. dbt Tests

We created:

```text
models/staging/schema.yml
```

Purpose:

```text
Add data quality tests for staging models.
```

Examples:

```yaml
- name: order_id
  tests:
    - not_null
    - unique
```

Meaning:

```text
order_id must not be missing.
order_id must be unique.
```

Command:

```powershell
dbt test
```

Result:

```text
PASS=18
```

This is a strong interview point because it shows you care about data quality.

## 30. Important Verification Queries

Check raw tables:

```sql
\dt raw.*
```

Check staging views:

```sql
\dv staging.*
```

Check final tables:

```sql
\dt staging.*
```

Count orders:

```sql
SELECT COUNT(*) FROM raw.olist_orders_dataset;
```

```sql
SELECT COUNT(*) FROM staging.stg_orders;
```

Expected:

```text
99441
```

View sample rows:

```sql
SELECT * FROM staging.stg_orders LIMIT 5;
```

Cleaner display in PostgreSQL:

```sql
\x
```

This toggles expanded display.

## 31. Problems We Fixed

Problem:

```text
empty compose file
```

Meaning:

```text
docker-compose.yml existed but had no valid content.
```

Fix:

```text
Paste correct PostgreSQL Docker Compose YAML and save the file.
```

Problem:

```text
dbt --version typed inside olist_db=#
```

Meaning:

```text
dbt command was typed inside PostgreSQL instead of PowerShell.
```

Fix:

```text
Use \q to exit PostgreSQL, then run dbt commands in PowerShell.
```

Problem:

```text
dbt-core 2.0.0-alpha.1 did not support PostgreSQL.
```

Fix:

```text
Use Python 3.12 virtual environment and stable dbt-postgres.
```

Problem:

```text
staging_staging.stg_orders
```

Meaning:

```text
Schema was set twice: once in profiles.yml and once in dbt_project.yml.
```

Fix:

```text
Remove +schema: staging from dbt_project.yml.
```

Problem:

```text
\dt staging.* did not show staging models.
```

Meaning:

```text
\dt shows tables only.
Staging models are views.
```

Fix:

```sql
\dv staging.*
```

Problem:

```text
(END)
```

Meaning:

```text
PostgreSQL opened long output in a pager.
```

Fix:

```text
Press q.
```

## 32. Current Project Status

Completed:

```text
Downloaded Olist dataset
Created data/raw folder
Created Python inspection script
Created Python data quality script
Created Docker PostgreSQL database
Created raw schema
Loaded 9 CSV files into PostgreSQL
Verified raw table counts
Installed stable dbt
Connected dbt to PostgreSQL
Created 7 staging models
Created 3 final analytics models
Added 18 passing dbt tests
Started project documentation
```

Current dbt models:

```text
staging.stg_orders
staging.stg_customers
staging.stg_order_items
staging.stg_payments
staging.stg_products
staging.stg_sellers
staging.stg_reviews
staging.customer_order_summary
staging.sales_by_category
staging.seller_performance
```

## 33. Interview Explanation

Short explanation:

```text
I built an end-to-end data engineering pipeline using the Olist e-commerce dataset.
I used Python and pandas to inspect and load raw CSV files into PostgreSQL.
I ran PostgreSQL in Docker for a reproducible local setup.
Then I used dbt to create cleaned staging views and final analytics tables.
I also added dbt tests to validate important fields such as order IDs, customer IDs, product IDs, and seller IDs.
```

Stronger explanation:

```text
The project follows a layered data architecture with raw, staging, and mart layers.
The raw layer stores original CSV data.
The staging layer standardizes data types, timestamps, city/state formatting, and column names.
The mart layer answers business questions such as customer order behavior, sales by category, and seller performance.
The project includes data quality checks and dbt tests, making it closer to a real analytics engineering workflow.
```

## 34. Commands Cheat Sheet

Activate virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Start PostgreSQL:

```powershell
docker compose up -d
```

Check Docker containers:

```powershell
docker ps
```

Connect to PostgreSQL:

```powershell
docker exec -it olist_postgres psql -U olist_user -d olist_db
```

Exit PostgreSQL:

```sql
\q
```

Inspect raw files:

```powershell
python scripts/inspect_raw_data.py
```

Check data quality:

```powershell
python scripts/check_data_quality.py
```

Load raw data:

```powershell
python scripts/load_raw_to_postgres.py
```

Check dbt connection:

```powershell
dbt debug
```

List dbt models:

```powershell
dbt ls
```

Run dbt models:

```powershell
dbt run
```

Run one dbt model:

```powershell
dbt run --select stg_orders
```

Run dbt tests:

```powershell
dbt test
```

## 35. Revision Checklist

Use this checklist to revise:

- Can I explain what the project does?
- Can I explain why raw, staging, and marts are separate?
- Can I explain what Docker does?
- Can I explain what PostgreSQL does?
- Can I explain what Python does in this project?
- Can I explain what dbt does?
- Can I explain the difference between `source()` and `ref()`?
- Can I explain one staging model?
- Can I explain one mart model?
- Can I explain `left join`, `group by`, `sum`, and `count distinct`?
- Can I explain why dbt tests matter?
- Can I run the project commands again from scratch?

## 36. Next Possible Steps

After revising this, good next steps are:

```text
1. Separate marts into a dedicated marts schema.
2. Add more dbt tests, including relationship tests.
3. Add dbt documentation and generate docs.
4. Add Airflow orchestration.
5. Create dashboard-ready reporting queries.
6. Push the project to GitHub with a strong README.
```

For now, the most important next learning step is:

```text
Revise this document and make sure you can explain the project in your own words.
```
