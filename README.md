# Olist E-Commerce Data Engineering Pipeline

## Project Overview

This project builds an end-to-end data engineering pipeline using the Brazilian E-Commerce Public Dataset by Olist.

The pipeline loads raw CSV files into PostgreSQL, transforms the data using dbt, and creates final analytics tables for business analysis.

## Tools Used

- Python
- pandas
- PostgreSQL
- Docker
- dbt
- SQL
- PowerShell

## Dataset

Dataset: Brazilian E-Commerce Public Dataset by Olist

The dataset contains Brazilian e-commerce order data, including:

- customers
- orders
- order items
- payments
- reviews
- products
- sellers
- geolocation data
- product category translations

## Pipeline Architecture

```text
Kaggle CSV files
   ↓
Python data inspection and quality checks
   ↓
Python load script
   ↓
PostgreSQL raw schema
   ↓
dbt staging models
   ↓
dbt final analytics models