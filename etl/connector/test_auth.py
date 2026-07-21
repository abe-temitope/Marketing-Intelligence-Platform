import os
from etl.config import config
from google.analytics.data_v1beta import BetaAnalyticsDataClient

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = config.GOOGLE_APPLICATION_CREDENTIALS

client = BetaAnalyticsDataClient()

metadata = client.get_metadata(name=f"properties/{config.GA4_PROPERTY_ID}/metadata")

print(f"Connected successfully. Found {len(metadata.dimensions)} dimensions and {len(metadata.metrics)} metrics available.")