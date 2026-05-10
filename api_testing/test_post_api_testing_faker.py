import datetime
import time
from faker import Faker
from datetime import datetime, timedelta
from playwright.sync_api import Playwright
import json
import requests

def test_create_booking(playwright: Playwright):
    base_url = "https://restful-booker.herokuapp.com"

    request_context = playwright.request.new_context()

    #random data
    faker = Faker()
    first_name = faker.first_name()
    last_name = faker.last_name()
    total_price = faker.random_int(min=100,max=1000)
    depositepaid = faker.boolean()
    checkin = datetime.now().strftime("%Y-%m-%d")
    checkout = (datetime.now()+timedelta(days=5)).strftime("%Y-%m-%d")
    additional = faker.word()

    request_body = {
                        "firstname" : first_name,
                        "lastname" : last_name,
                        "totalprice" : total_price,
                        "depositpaid" : depositepaid ,
                        "bookingdates" : {
                        "checkin" : checkin,
                        "checkout" : checkout
                        },
                        "additionalneeds" : additional
                    }

    response = request_context.post(f"{base_url}/booking",data=request_body)
    response_body = response.json()
    print("request ==========>",response_body)

    #validaton
    assert response.ok
    assert response.status == 200

    #field validation
    booking = response_body["booking"]

    assert "booking" in response_body
    assert "checkin" in booking["bookingdates"]


    #Value validation
    assert booking["firstname"] == first_name
    assert booking["lastname"] == last_name
    assert booking["bookingdates"]["checkin"] == checkin
    assert booking["bookingdates"]["checkout"] == checkout