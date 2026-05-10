from playwright.sync_api import Playwright
import json
import requests

def test_create_booking(playwright: Playwright):
    base_url = "https://restful-booker.herokuapp.com"

    request_context = playwright.request.new_context()

    request_body = {
                        "firstname" : "Jim",
                        "lastname" : "Brown",
                        "totalprice" : 111,
                        "depositpaid" : True,
                        "bookingdates" : {
                            "checkin" : "2018-01-01",
                            "checkout" : "2019-01-01"
                        },
                        "additionalneeds" : "Breakfast"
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
    assert booking["firstname"] == "Jim"
    assert booking["lastname"] == "Brown"
    assert booking["bookingdates"]["checkin"] == "2018-01-01"
    assert booking["bookingdates"]["checkout"] == "2019-01-01"