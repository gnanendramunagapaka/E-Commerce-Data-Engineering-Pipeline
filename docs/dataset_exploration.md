# Olist Dataset Exploration Report

## Dataset overview

| dataset     |   rows |   columns |   duplicate_rows |   memory_mb |
|:------------|-------:|----------:|-----------------:|------------:|
| orders      |  99441 |         8 |                0 |       52.94 |
| customers   |  99441 |         5 |                0 |       26.59 |
| order_items | 112650 |         7 |                0 |       35.99 |
| products    |  32951 |         9 |                0 |        6.3  |
| payments    | 103886 |         5 |                0 |       16.23 |
| sellers     |   3095 |         4 |                0 |        0.59 |

## Missing values

Only columns containing missing values are listed.

| dataset   | column                        |   missing_count |   missing_percentage |
|:----------|:------------------------------|----------------:|---------------------:|
| orders    | order_approved_at             |             160 |                 0.16 |
| orders    | order_delivered_carrier_date  |            1783 |                 1.79 |
| orders    | order_delivered_customer_date |            2965 |                 2.98 |
| products  | product_category_name         |             610 |                 1.85 |
| products  | product_name_lenght           |             610 |                 1.85 |
| products  | product_description_lenght    |             610 |                 1.85 |
| products  | product_photos_qty            |             610 |                 1.85 |
| products  | product_weight_g              |               2 |                 0.01 |
| products  | product_length_cm             |               2 |                 0.01 |
| products  | product_height_cm             |               2 |                 0.01 |
| products  | product_width_cm              |               2 |                 0.01 |

## Dataset relationships

| parent_dataset   | parent_key   | child_dataset   | child_key   |   parent_unique_keys |   child_unique_keys |   unmatched_child_keys |
|:-----------------|:-------------|:----------------|:------------|---------------------:|--------------------:|-----------------------:|
| orders           | customer_id  | customers       | customer_id |                99441 |               99441 |                      0 |
| orders           | order_id     | order_items     | order_id    |                99441 |               98666 |                      0 |
| orders           | order_id     | payments        | order_id    |                99441 |               99440 |                      0 |
| order_items      | product_id   | products        | product_id  |                32951 |               32951 |                      0 |
| order_items      | seller_id    | sellers         | seller_id   |                 3095 |                3095 |                      0 |

## Important note

This report describes the original data. No raw CSV files were modified or cleaned.