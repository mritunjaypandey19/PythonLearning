import sys
from pathlib import Path

import requests

# Add parent directory to path to enable imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from utilities.config_reader import read_config

class UsersAPI:
    def __init__(self):
        config = read_config()
        self.base_url = config["base_url"]
        self.headers = {"Authorization": f"Bearer {config['auth_token']}"}

    def get_users(self):
        return requests.get(f"{self.base_url}/users", headers=self.headers)

    def get_user_by_id(self, user_id):
        return requests.get(f"{self.base_url}/users/{user_id}", headers=self.headers)