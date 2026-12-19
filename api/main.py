
from fastapi import FastAPI
from api.routers import airlflow_pj, kafka_pj


app = FastAPI(
    title="Data Engineer Project API",
    description="Fake product, order, and user data for the Airflow and Kafka projects.",
)

app.include_router(airlflow_pj.router)
app.include_router(kafka_pj.router)