import os
import gspread
import pandas as pd
from oauth2client.service_account import ServiceAccountCredentials
from dotenv import load_dotenv

load_dotenv()


def get_gsheet_client():
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive",
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name(
        os.getenv("CRENDENTIAL_JSON"), scope
    )
    return gspread.authorize(creds)


def get_worksheet(sheet_name: str):
    gc = get_gsheet_client()
    sh = gc.open_by_url(os.getenv("GOOGLE_SHEET_URL"))
    return sh.worksheet(sheet_name)

def get_dataframe(sheet_name: str):
    ws = get_worksheet(sheet_name)
    data = ws.get_all_records()
    return pd.DataFrame(data)

def save_dataframe(sheet_name: str, df: pd.DataFrame):
    ws = get_worksheet(sheet_name)
    ws.clear()
    ws.update([df.columns.values.tolist()] + df.values.tolist())