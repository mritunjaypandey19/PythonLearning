import pytest

@pytest.mark.smoke
def test_get_users(api_client, logger):
    logger.info("Running API test: get_users")
    response = api_client.get_users()
    assert response.status_code == 200
    logger.info("API response OK")

@pytest.mark.parametrize("user_id", [1, 5])
def test_get_user_by_id(api_client, user_id, logger):
    logger.info(f"Fetching user with ID: {user_id}")
    response = api_client.get_user_by_id(user_id)
    assert response.status_code == 200