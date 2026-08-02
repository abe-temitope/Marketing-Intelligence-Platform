import os
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from etl.config import config

SCOPES = ["https://www.googleapis.com/auth/analytics.readonly"]


def get_credentials():
    """Returns valid credentials for the active auth mode, per ADR-003/ADR-004."""
    if config.GA4_AUTH_MODE == "service_account":
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = config.GOOGLE_APPLICATION_CREDENTIALS
        return None  # BetaAnalyticsDataClient() picks this up automatically

    # oauth mode
    creds = None
    if os.path.exists(config.GA4_OAUTH_TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(config.GA4_OAUTH_TOKEN_FILE, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("credentials/oauth_client_secret.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open(config.GA4_OAUTH_TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return creds