import unittest
from api_development import app
from fastapi.testclient import TestClient

client = TestClient(app)

class TestAPI(unittest.TestCase):
    def test_create_user(self):
        response = client.post("/users", json={"name": "Test"})
        self.assertEqual(response.status_code, 200)

if __name__ == "__main__":
    unittest.main()
