

# Data Quality Validation Report

## 1. Project Overview

**Project:** E-Commerce Data Engineering Pipeline
**Dataset:** Olist Brazilian E-Commerce Public Dataset
**Validation tool:** Python, Pandas
**Datasets validated:** 6

A data quality assessment was performed on the extracted and transformed datasets to identify missing values, duplicate records, invalid numeric values, and broken relationships.

## 2. Dataset Summary

| Dataset | Records |
|---|---:|
| Orders | 99,441 |
| Customers | 99,441 |
| Order Items | 112,650 |
| Products | 32,951 |
| Payments | 103,886 |
| Sellers | 3,095 |
| **Total** | **451,464** |

## 3. Missing Value Analysis

### Orders
- order_approved_at: 160 missing values (0.16%)
- order_delivered_carrier_date: 1,783 missing values (1.79%)
- order_delivered_customer_date: 2,965 missing values (2.98%)

### Products
- product_category_name: 610 missing values (1.85%)
- product_name_lenght: 610 missing values (1.85%)
- product_description_lenght: 610 missing values (1.85%)
- product_photos_qty: 610 missing values (1.85%)
- product_weight_g: 2 missing values (0.01%)
- product_length_cm: 2 missing values (0.01%)
- product_height_cm: 2 missing values (0.01%)
- product_width_cm: 2 missing values (0.01%)

No missing values were detected in customers, order_items, payments, or sellers.

**Observation:** Missing values were retained because they may represent incomplete orders or unavailable product information. No records were deleted or automatically imputed.

## 4. Duplicate Analysis

- Duplicate rows detected: 0 across all six datasets.
- Duplicate primary-key combinations detected: 0 across all six datasets.

The tested primary and composite keys were unique.

## 5. Numeric Value Validation

The following checks were performed:

- Order item prices and freight values were checked for negative values.
- Payment values and installment counts were checked for invalid values.
- Product weights and dimensions were checked for negative values.

No negative prices, freight values, payment amounts, product weights, or dimensions were detected.

Two payment records contained zero installments:

| Order ID | Payment Type | Installments | Payment Value |
|---|---|---:|---:|
| 744bade1fcf9ff3f31d860ace076d422 | credit_card | 0 | 58.69 |
| 1a57108394169c0b47d8f876acc9ba2d | credit_card | 0 | 129.94 |

**Observation:** Zero installments are unusual for credit-card payments and were flagged for investigation. Original values were preserved.

## 6. Referential Integrity Validation

The following relationships were checked:

| Child Dataset | Foreign Key | Parent Dataset | Unmatched Records |
|---|---|---|---:|
| Orders | customer_id | Customers | 0 |
| Order Items | order_id | Orders | 0 |
| Order Items | product_id | Products | 0 |
| Order Items | seller_id | Sellers | 0 |
| Payments | order_id | Orders | 0 |

All tested relationships passed with zero unmatched records.

## 7. Conclusion

The validation process successfully examined 451,464 records across six datasets.

The assessment identified:
- Missing values in order and product information.
- Two unusual credit-card installment values.
- No duplicate records or duplicate key combinations.
- No broken relationships among the tested datasets.
- No negative values in the checked business metrics.

The original data was preserved without deleting records or automatically replacing values.

The datasets are ready for the next stage of preparation, subject to documenting and handling the identified anomalies appropriately.
