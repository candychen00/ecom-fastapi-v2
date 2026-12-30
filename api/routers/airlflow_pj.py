
from fastapi import APIRouter, Query
from faker import Faker
from datetime import date

from api.lists import airflow_product_list



router = APIRouter(
    prefix = "/airflow_pj",
    tags= ["Airflow Project"]
)


fake = Faker('en_US')
fake.seed_instance()





@router.get("/product_list")
def get_product_list():
    return airflow_product_list



@router.get("/fake_customers")
def get_fake_customers(
            num: int = Query(default=1, ge=1, le=50)
    ):
    cust_to_return = []
    for i in range(num):
        cust_to_return.append(
            {
                "customer_id": fake.uuid4(),
                'name': fake.name(),
                'email': fake.email(),
                'state': fake.state(),
                'signup_date': fake.date_between(start_date= date(2026, 1, 1), end_date=date(2026, 6, 30)),
            }
        )
    return cust_to_return