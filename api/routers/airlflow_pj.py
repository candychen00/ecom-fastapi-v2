
from fastapi import APIRouter

from api.lists import airflow_product_list



router = APIRouter(
    prefix = "/airflow_pj",
    tags= ["Airflow Project"]
)


@router.get("/product_list")
def get_product_list():
    return airflow_product_list