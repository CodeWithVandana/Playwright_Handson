import pytest
import json
from playwright.sync_api import sync_playwright


def test_fake_store_api_with_playwright():
    """Test API using Playwright's APIRequestContext."""

    endpoint = "https://fakestoreapi.com/products/1"

    with sync_playwright() as pw:
        # Create API request context using a browser context
        request_context = pw.request.new_context()

        print("\n" + "="*80)
        print(f"Sending GET request to: {endpoint}")
        print("="*80)

        # Step 2: Send GET request
        response = request_context.get(endpoint)

        # Step 3: Verify status code
        status_code = response.status
        print(f"\nResponse Status Code: {status_code}")
        assert status_code == 200, f"Expected status 200, got {status_code}"
        print("✓ Status code 200 verified")

        # Parse JSON response
        response_data = response.json()

        # Step 4: Validate required keys
        required_keys = ["id", "title", "price", "category", "description"]
        print(f"\nValidating required keys: {required_keys}")

        for key in required_keys:
            assert key in response_data, f"Missing required key: {key}"
            print(f"✓ Key '{key}' found in response")

        # Step 5: Verify expected values
        print("\nValidating expected values:")

        expected_values = {
            "id": 1,
            "price": 109.95,
            "category": "men's clothing"
        }

        for key, expected_value in expected_values.items():
            actual_value = response_data.get(key)
            assert actual_value == expected_value, \
                f"Expected {key}={expected_value}, got {actual_value}"
            print(f"✓ {key}: {actual_value} (expected: {expected_value})")

        # Step 6: Log complete response body
        print("\n" + "="*80)
        print("Complete Response Body:")
        print("="*80)
        print(json.dumps(response_data, indent=2))
        print("="*80)

        # Additional validations
        print("\nAdditional Response Details:")
        print(f"✓ Title: {response_data.get('title')}")
        print(f"✓ Description: {response_data.get('description')[:100]}...")

        # Verify response headers
        print("\nResponse Headers:")
        headers = response.headers
        print(f"✓ Content-Type: {headers.get('content-type')}")
        print(f"✓ Status: {status_code}")

        print("\n✓ All assertions passed successfully!")


if __name__ == "__main__":
    test_fake_store_api_with_playwright()


