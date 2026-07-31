from google_auth_oauthlib.flow import InstalledAppFlow
from google.analytics.data_v1beta import BetaAnalyticsDataClient
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from etl.config import config
import os


SCOPES = [
    "https://www.googleapis.com/auth/analytics.readonly"
]

TOKEN_FILE = config.GA4_OAUTH_TOKEN_FILE
CLIENT_SECRET_FILE = "credentials/oauth_client_secret.json"


def get_credentials():
    creds = None

    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE,
            SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                CLIENT_SECRET_FILE,
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return creds


credentials = get_credentials()

client = BetaAnalyticsDataClient(
    credentials=credentials
)

metadata = client.get_metadata(
    name=f"properties/{config.GA4_PROPERTY_ID}/metadata"
)

print(
    f"Connected successfully. Found {len(metadata.dimensions)} dimensions and {len(metadata.metrics)} metrics available."
)