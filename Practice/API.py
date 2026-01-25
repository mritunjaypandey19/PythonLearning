import sys
import requests
import json
import os
import string
import random

base_url = 'https://gorest.co.in'
auth_token = 'Bearer 40dc78dca37b95ef03ad46758d85818ad065b5940d5451d46526973dc8572070'

get_endpoint = '/public/v2/users' 

#get_request:
def get_request(endpoint):
    url = f"{base_url}{endpoint}"
    print(f"GET Request URL: {url}")
    headers = {
        'Authorization': auth_token,
        'Content-Type': 'application/json'
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 200, f"GET request failed with status code {response.status_code}"
    json_data = response.json()
    json_string = json.dumps(json_data, indent=4)
    print(f"Response JSON:\n{json_string}")
    return json_string
    print(f"++++++++++++++Get is Done")


#post_request:
def generate_random_string(length=8):
    letters = string.ascii_letters
    return ''.join(random.choice(letters) for i in range(length))

def post_request(endpoint, data):
    url = f"{base_url}{endpoint}"
    print(f"POST Request URL: {url}")
    headers = {
        'Authorization': auth_token,
        'Content-Type': 'application/json'
    }
    
    data = {
        "name": generate_random_string(10),
        "gender": "male",
        "email": f"{generate_random_string(5)}@example.com",
        "status": "active"
    }
    response = requests.post(url, headers=headers, data=json.dumps(data))
    assert response.status_code == 201, f"POST request failed with status code {response.status_code}"
    json_data = response.json()
    json_string = json.dumps(json_data, indent=4)
    print(f"Response JSON:\n{json_string}")
    user_id =json_data['id'] 
    return user_id
    print(f"++++++++++++++Post is Done")

#put_request:
def put_request(endpoint, data,user_id):
    url = f"{base_url}{endpoint}/{user_id}"
    print(f"PUT Request URL: {url}")
    headers = {
        'Authorization': auth_token,
        'Content-Type': 'application/json'
    }
    data = {
        "name": generate_random_string(10),
        "gender": "female",
        "email": f"{generate_random_string(5)}@example.com",
        "status": "active"
    }
    response = requests.put(url, headers=headers, data=json.dumps(data))
    assert response.status_code == 200, f"PUT request failed with status code {response.status_code}"
    json_data = response.json()
    json_string = json.dumps(json_data, indent=4)
    print(f"Response JSON:\n{json_string}")
    return json_string
    print(f"++++++++++++++Put is Done")

#delete_request:
def delete_request(endpoint,user_id):
    url = f"{base_url}{endpoint}/{user_id}"
    print(f"DELETE Request URL: {url}")
    headers = {
        'Authorization': auth_token,
        'Content-Type': 'application/json'
    }
    response = requests.delete(url, headers=headers)
    assert response.status_code == 204, f"DELETE request failed with status code {response.status_code}"
    print(f"User with ID {user_id} deleted successfully.")
    print(f"++++++++++++++Delete is Done")  

# Example usage:
if __name__ == "__main__":
    # GET request
    get_request(get_endpoint)

    # POST request
    user_id = post_request(get_endpoint, data={})

    # PUT request
    put_request(get_endpoint, data={}, user_id=user_id)

    # DELETE request
    delete_request(get_endpoint, user_id=user_id)