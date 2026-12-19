# ecom-fastapi-v2

A FastAPI service that serves fake e-commerce data (products, orders, customers, users) as a source for the Airflow and Kafka data engineering projects.

Deployed on **Render**.

<br>

## Tech stack

- Python 3.12, managed with uv
- FastAPI
- Faker, for generating the fake data

<br>

## Getting started

### 1. Install dependencies

```bash
uv sync
```

### 2. Set the API key

Create a `.env` file in the project root:

```env
API_KEY=your-secret-key
```

### 3. Run the dev server

```bash
uv run --env-file .env fastapi dev api/main.py
```

The API runs at http://127.0.0.1:8000, with interactive docs at http://127.0.0.1:8000/docs.

<br>

## Authentication

Every endpoint needs the API key in the `X-API-Key` header. A missing or wrong key returns `401 Unauthorized`.

```bash
curl -H "X-API-Key: your-secret-key" "http://127.0.0.1:8000/kafka_pj/fake_users?num=5"
```

In the `/docs` page, click **Authorize** and enter the key.

<br>

## Endpoints

### Airflow project (`/airflow_pj`)

| Method | Path | Description |
| --- | --- | --- |
| GET | `/airflow_pj/product_list` | Fixed list of 40 fruit products (juice, jam, snacks, …) |

### Kafka project (`/kafka_pj`)

| Method | Path | Query params | Description |
| --- | --- | --- | --- |
| GET | `/kafka_pj/fake_customers` | `num` (1–50, default 1) | Fake customers |
| GET | `/kafka_pj/fake_orders` | `num` (1–50, default 1) | Fake `order_created` events |
| GET | `/kafka_pj/fake_orders/product_list` | none | Fixed list of 20 products used in orders |
| GET | `/kafka_pj/fake_users` | `num` (1–20, default 1) | Fake users with free or premium membership |

<br>

## Project structure

```
api/
├── main.py              # App entry point; applies API key auth to all routes
├── auth.py              # X-API-Key header check
├── lists.py             # Static product and country data
└── routers/
    ├── airlflow_pj.py   # /airflow_pj routes
    └── kafka_pj.py      # /kafka_pj routes
```

<br>

## Deployment

Hosted on Render. Set `API_KEY` as an environment variable in the Render service settings.
