
from fastapi import FastAPI, Depends
from api.routers import airlflow_pj, kafka_pj
from api.auth import verify_api_key



app = FastAPI(
    title="Data Engineer Project API",
    description="Fake product, order, and user data for the Airflow and Kafka projects.",
    dependencies=[Depends(verify_api_key)]
)


app.include_router(airlflow_pj.router)
app.include_router(kafka_pj.router)