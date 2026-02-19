import unittest
from core.engine import ThreatEngine
from core.anomaly_detection import AnomalyDetector
from core.incident_response import IncidentResponsePlan

class TestThreatEngine(unittest.TestCase):
    def test_process_threats(self):
        engine = ThreatEngine()
        threats = ["malware", "phishing", "denial_of_service"]
        results = engine.process_threats(threats)
        expected_results = {
            "malware": True,
            "phishing": True,
            "denial_of_service": True
        }
        self.assertEqual(results, expected_results)

class TestAnomalyDetector(unittest.TestCase):
    def test_detect_anomalies(self):
        detector = AnomalyDetector()
        data_points = [1.2, 3.4, 5.6, 99.0, 7.8]
        anomalies = detector.detect_anomalies(data_points)
        expected_anomalies = [99.0]
        self.assertEqual(anomalies, expected_anomalies)

class TestIncidentResponsePlan(unittest.TestCase):
    def test_generate_response_plan(self):
        response_plan = IncidentResponsePlan()
        threat_type = "phishing"
        plan = response_plan.generate_response_plan(threat_type)
        expected_plan = {
            "type": "phishing",
            "response": "isolate the system and report to security team"
        }
        self.assertEqual(plan, expected_plan)

if __name__ == '__main__':
    unittest.main()