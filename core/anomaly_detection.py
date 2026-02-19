# auroracygnus/core/anomaly_detection.py

import numpy as np
from sklearn.ensemble import IsolationForest

class AnomalyDetectionService:
    def __init__(self):
        self.model = IsolationForest(random_state=42)
        self.threshold = None

    def fit(self, data):
        """
        Train the anomaly detection model.

        :param data: The training dataset.
        """
        self.model.fit(data)

    def detect(self, data):
        """
        Detect anomalies in the input data.

        :param data: The input data to be analyzed.
        :return: A list of anomaly scores.
        """
        return self.model.decision_function(data)

    def set_threshold(self, threshold):
        """
        Set the anomaly detection threshold.

        :param threshold: The threshold value.
        """
        self.threshold = -threshold

    def is_anomalous(self, anomaly_scores):
        """
        Determine if an anomaly score indicates an anomalous data point.

        :param anomaly_scores: List of anomaly scores.
        :return: A list of boolean values indicating whether each data point is anomalous.
        """
        return anomaly_scores < self.threshold