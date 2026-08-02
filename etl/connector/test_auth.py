from etl.connector import auth
from etl.config import config
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.analytics.data_v1beta.types import CheckCompatibilityRequest, Dimension, Metric

credentials = auth.get_credentials()
client = BetaAnalyticsDataClient(credentials=credentials)


def check(label, dimensions, metrics):
    request = CheckCompatibilityRequest(
        property=f"properties/{config.GA4_PROPERTY_ID}",
        dimensions=[Dimension(name=d) for d in dimensions],
        metrics=[Metric(name=m) for m in metrics],
    )
    response = client.check_compatibility(request)

    print(f"\n=== {label} ===")
    print("Dimensions:")
    for d in response.dimension_compatibilities:
        print(f"  {d.dimension_metadata.api_name}: {d.compatibility.name}")
    print("Metrics:")
    for m in response.metric_compatibilities:
        print(f"  {m.metric_metadata.api_name}: {m.compatibility.name}")


check(
    "Check 1: Geography + Channel",
    dimensions=["country", "city", "sessionDefaultChannelGroup", "sessionSource", "sessionMedium", "sessionCampaignName"],
    metrics=["sessions", "keyEvents"],
)

check(
    "Check 2: eventName + Channel/Campaign + keyEvents",
    dimensions=["eventName", "sessionDefaultChannelGroup", "sessionCampaignName"],
    metrics=["keyEvents"],
)