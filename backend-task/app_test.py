import unittest
import requests
import os
import psycopg2
from dotenv import load_dotenv


load_dotenv()
class TestAPI(unittest.TestCase):
    URL = "http://127.0.0.1:5000/api/createtask"

    @classmethod
    def setUpClass(cls):
        url = os.getenv("DATABASE_URL")

        cls.conn = psycopg2.connect(url)

    @classmethod
    def tearDownClass(cls):
        cls.conn.close()

    def setUp(self):
        with self.conn:
            with self.conn.cursor() as cursor:
                cursor.execute("DELETE FROM tasks;")

    def test_successfull_task_creation(self):
        payload ={
            "title": "Test",
            "description": "unit test",
            "status": "Pending",
            "due_datetime": "2025-01-01T10:00"  
        }

        response = requests.post(self.URL, json=payload)

        self.assertEqual(response.status_code, 201)

        data = response.json()

        self.assertEqual(data["message"], "Task created successfully")
        self.assertEqual(data["task"]["title"], payload["title"])
        self.assertEqual(data["task"]["status"], payload["status"])
        self.assertEqual(data["task"]["due_datetime"], payload["due_datetime"])

    def test_missing_title(self):
        payload ={
            "title": "",
            "description": "unit test",
            "status": "Pending",
            "due_datetime": "2025-01-01T10:00"  
        }

        response = requests.post(self.URL, json=payload)
        data = response.json()

        self.assertEqual(response.status_code, 400)
        self.assertEqual(data["error"], "title is required")

    def test_missing_status(self):
        payload ={
            "title": "test missing status",
            "description": "check for status",
            "status": "",
            "due_datetime": "2025-01-01T10:00"  
        }

        response = requests.post(self.URL, json=payload)
        data = response.json()

        self.assertEqual(response.status_code, 400)
        self.assertEqual(data["error"], "status is required")

    def test_missing_dueDate(self):
        payload ={
            "title": "test missing due date",
            "description": "check for due date",
            "status": "Pending",
            "due_datetime": ""  
        }

        response = requests.post(self.URL, json=payload)
        data = response.json()

        self.assertEqual(response.status_code, 400)
        self.assertEqual(data["error"], "due date/time is required")

    def test_wrong_status(self):
        payload ={
            "title": "test wrong status",
            "description": "incorrect spelling",
            "status": "Pendsdfing",
            "due_datetime": "2025-01-01T10:00"  
        }

        response = requests.post(self.URL, json=payload)
        data = response.json()

        self.assertEqual(response.status_code, 400)
        self.assertEqual(data["error"], "Status must be Pending, In Progress or Completed")

    def test_status_pending(self):
        payload ={
            "title": "pending test",
            "description": "test pending",
            "status": "Pending",
            "due_datetime": "2025-01-01T10:00"  
        }

        response = requests.post(self.URL, json=payload)
        data = response.json()

        self.assertEqual(data["message"], "Task created successfully")

    def test_status_inProgress(self):
        payload ={
            "title": "in progress test",
            "description": "test in progress",
            "status": "In Progress",
            "due_datetime": "2025-01-01T10:00"  
        }

        response = requests.post(self.URL, json=payload)
        data = response.json()

        self.assertEqual(data["message"], "Task created successfully")   

    def test_status_completed(self):
        payload ={
            "title": "completed test",
            "description": "test completed",
            "status": "Pending",
            "due_datetime": "2025-01-01T10:00"  
        }

        response = requests.post(self.URL, json=payload)
        data = response.json()

        self.assertEqual(data["message"], "Task created successfully") 

if __name__ == "__main__":
    unittest.main()