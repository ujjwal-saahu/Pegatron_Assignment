import unittest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

class TestCreateUser(unittest.TestCase):
    def test_empty_name(self):
        response = client.post("/create_user/", json={"name": "", "age": 25})
        self.assertEqual(response.status_code, 400)
        self.assertIn("Name cannot be empty", response.text)

    def test_age_999(self):
        response = client.post("/create_user/", json={"name": "TestUser", "age": 999})
        self.assertEqual(response.status_code, 400)
        self.assertIn("Age cannot be 999", response.text)

if __name__ == '__main__':
    unittest.main()
