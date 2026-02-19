import unittest
from api.routes import get_threat_intelligence, detect_anomaly, plan_incident_response

class TestAPITest(unittest.TestCase):

    def test_get_threat_intelligence(self):
        result = get_threat_intelligence()
        self.assertIsNotNone(result)
        
    def test_detect_anomaly(self):
        data = {}  # Replace with actual data if needed
        result = detect_anomaly(data)
        self.assertIsNotNone(result)

    def test_plan_incident_response(self):
        data = {}  # Replace with actual data if needed
        result = plan_incident_response(data)
        self.assertIsNotNone(result)

if __name__ == '__main__':
    unittest.main()