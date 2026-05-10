'''create booking (post) ---> booking ID
get booking details (GET) ---> ByID , by name, by dates
create token (POST/auth)
partial update booking (patch)
full update butting (put)
delete booking (Delete)
'''
import json

import pytest
from playwright.sync_api import Playwright

#base_url
base_url = "https://restful-booker.herokuapp.com"

#reading json file
def read_json(file_path):
    file = open(file_path,"r")
    return json.load(file)


#fixture - to create on request context which is common for all
@pytest.fixture(scope="session")
def request_context(playwright: Playwright):
    context = playwright.request.new_context()
    yield context
    context.dispose()

# 1 . create booking (post) ---> booking ID
def test_create_booking(request_context):
    data = read_json("testdata_api/post_request_body.json")   # Read the data from the json file
    response = request_context.post(f"{base_url}/booking",data = data)
    #validation
    assert response.status == 200
    assert response.ok,  "Post request failed"

    # Response body
    response_body = response.json()
    print("response body ====>",response_body)

    # Validation on fields
    assert "bookingid" in response_body
    assert "booking" in response_body

    booking  = response_body["booking"]

    assert booking["firstname"] == data["firstname"]
    assert booking["lastname"] == data["lastname"]

    assert booking["bookingdates"]["checkin"] == data["bookingdates"]["checkin"]
    assert booking["bookingdates"]["checkout"] == data["bookingdates"]["checkout"]
# to capture booking id - 2 ways
    #we are making bookingid as global to access in other test methods
    global booking_id
    booking_id = response_body["bookingid"]

# 2. Get booking details by id, by name, by checkin and check out
def test_get_booking_by_id(request_context):
    response = request_context.get(f"{base_url}/booking/{booking_id}")

    assert response.status == 200
    assert response.ok, "Get request failed"
    booking_details = response.json()

    print(f"booking details fetched by {booking_id} ====>",booking_details)

    assert "firstname" in booking_details
    assert "lastname" in booking_details


def test_get_booking_by_name(request_context):

    name_params = {"firstname":"John", "lastname":"Smith"}
    #passing query paramater - actual url https://restful-booker.herokuapp.com/booking?firstname=sally&lastname=brown

    response = request_context.get(f"{base_url}/booking/",params= name_params)

    assert response.status == 200
    print(f"booking details fetched by names {name_params} ====>",response)

    response_body = response.json()
    assert len(response_body) > 0

    for booking_id in response_body:
        assert "bookingid" in booking_id

def test_get_booking_by_dates(request_context):

    date_params = {"checkin":"2025-12-15", "checkout":"2025-12-20 "}
    #passing query paramater - actual url https://restful-booker.herokuapp.com/booking?firstname=sally&lastname=brown

    response = request_context.get(f"{base_url}/booking",params= date_params)

    assert response.status == 200



































