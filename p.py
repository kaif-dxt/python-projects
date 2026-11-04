"""Small Google Search Console extractor.

OAuth login via google-auth-oauthlib, API calls via requests, output via pandas.
Setup: pip install requests pandas google-auth google-auth-oauthlib
Put client_secret.json next to this file. First run opens a browser to log in.
"""
import os
from datetime import date, timedelta
from urllib.parse import quote

import pandas as pd
import requests
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/webmasters.readonly"]
SITE_URL = "https://z771.wordpress.com/"  # must match your property exactly
DAYS = 28
DIMENSIONS = ["date", "query", "page", "country", "device"]
PAGE_SIZE = 25000  # API maximum per request


def get_token():
    """Return a valid access token, logging in or refreshing as needed."""
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file("client_secret.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as f:
            f.write(creds.to_json())
    return creds.token


def fetch_rows(token, start, end):
    """Query Search Analytics, paginating with startRow until no rows remain."""
    endpoint = (
        "https://www.googleapis.com/webmasters/v3/sites/"
        f"{quote(SITE_URL, safe='')}/searchAnalytics/query"
    )
    headers = {"Authorization": f"Bearer {token}"}
    rows, start_row = [], 0
    while True:
        body = {
            "startDate": start,
            "endDate": end,
            "dimensions": DIMENSIONS,
            "rowLimit": PAGE_SIZE,
            "startRow": start_row,
        }
        resp = requests.post(endpoint, headers=headers, json=body, timeout=60)
        resp.raise_for_status()
        batch = resp.json().get("rows", [])
        rows.extend(batch)
        if len(batch) < PAGE_SIZE:
            break
        start_row += PAGE_SIZE
    return rows


def to_dataframe(rows):
    """Flatten the API's 'keys' list into one column per dimension."""
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    keys = pd.DataFrame(df["keys"].tolist(), columns=DIMENSIONS)
    return pd.concat([keys, df[["clicks", "impressions", "ctr", "position"]]], axis=1)


def main():
    end = date.today() - timedelta(days=3)  # GSC data lags by a couple of days
    start = end - timedelta(days=DAYS)
    token = get_token()
    rows = fetch_rows(token, start.isoformat(), end.isoformat())
    df = to_dataframe(rows)
    if df.empty:
        print("No data returned. Check SITE_URL and the date range.")
        return
    os.makedirs("data", exist_ok=True)
    out = f"data/gsc_{end.isoformat()}.csv"
    df.to_csv(out, index=False)
    print(f"Saved {len(df)} rows to {out}")
    print(df.sort_values("clicks", ascending=False).head(10))


if __name__ == "__main__":
    main()