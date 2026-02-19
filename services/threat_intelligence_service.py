from typing import List, Optional

class ThreatIntelligenceService:
    """
    Service class for handling threat intelligence operations.
    """

    def __init__(self):
        """
        Initializes the ThreatIntelligenceService with necessary dependencies.
        """
        self.sources = []

    def add_source(self, source: str):
        """
        Adds a new threat intelligence data source.

        Args:
            source (str): The URL or path of the threat intelligence data source.
        """
        if source not in self.sources:
            self.sources.append(source)

    def fetch_threat_intelligence_data(self) -> List[str]:
        """
        Fetches threat intelligence data from all registered sources.

        Returns:
            List[str]: A list of threat intelligence records.
        """
        data = []
        for source in self.sources:
            if source.startswith('http'):
                # Simulate fetching data from a URL
                data.extend(self._fetch_from_url(source))
            else:
                # Simulate fetching data from a file path
                data.extend(self._fetch_from_file(source))
        return data

    def process_threat_intelligence_data(
        self, data: List[str], **kwargs
    ) -> List[dict]:
        """
        Processes threat intelligence data.

        Args:
            data (List[str]): A list of threat intelligence records.
            kwargs: Additional keyword arguments for the processing pipeline.

        Returns:
            List[dict]: Processed threat intelligence records as dictionaries.
        """
        processed_data = []
        for record in data:
            # Example processing logic: extract key information
            try:
                key_info = self._extract_key_information(record)
                processed_data.append(key_info)
            except Exception as e:
                print(f"Error processing record: {record}. Error: {e}")

        return processed_data

    def _fetch_from_url(self, url: str) -> List[str]:
        """
        Simulates fetching threat intelligence data from a URL.

        Args:
            url (str): The URL of the data source.

        Returns:
            List[str]: A list of threat intelligence records.
        """
        # Example implementation: fetch data and parse
        return ["Record1", "Record2"]

    def _fetch_from_file(self, path: str) -> List[str]:
        """
        Simulates fetching threat intelligence data from a file.

        Args:
            path (str): The path of the data source file.

        Returns:
            List[str]: A list of threat intelligence records.
        """
        # Example implementation: read file and parse
        with open(path, 'r') as file:
            return [line.strip() for line in file.readlines()]

    def _extract_key_information(self, record: str) -> dict:
        """
        Extracts key information from a threat intelligence record.

        Args:
            record (str): The threat intelligence record as a string.

        Returns:
            dict: A dictionary containing the extracted key information.
        """
        # Example implementation: extract fields
        if '=' in record:
            key, value = record.split('=', 1)
            return {"key": key.strip(), "value": value.strip()}
        else:
            raise ValueError("Invalid record format")