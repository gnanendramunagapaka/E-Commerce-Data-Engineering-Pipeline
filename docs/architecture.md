
# E-Commerce Data Engineering Pipeline Architecture

```mermaid
flowchart TD
    A[Olist Raw CSV Dataset]

    subgraph Local Pipeline
        B[Python Extraction]
        C[Pandas Transformation]
        D[Data Validation]
        E[PostgreSQL Database]
        F[SQL Analytics]
        B --> C --> D --> E --> F
    end

    subgraph AWS Data Pipeline
        G[Python Boto3 Upload]
        H[Amazon S3 - Raw Data]
        I[AWS Glue Crawler]
        J[AWS Glue Data Catalog]
        K[Amazon Athena]
        L[Athena Analytical Queries]

        G --> H --> I --> J --> K --> L
    end

    A --> B
    A --> G
```
