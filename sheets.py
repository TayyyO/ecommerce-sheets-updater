import requests
import pandas as pd
import gspread
from google.oauth2.service_account import Credentials

def run_pipeline():
    # Authenticate
    scopes = [
        'https://www.googleapis.com/auth/spreadsheets',
        'https://www.googleapis.com/auth/drive'
    ]

    creds = Credentials.from_service_account_file('creds.json', scopes=scopes)
    gc = gspread.authorize(creds)

    # Open your Google Sheet — replace with your exact sheet name
    sh = gc.open_by_url('https://docs.google.com/spreadsheets/d/1AyB1rIs4rBm-yHIY0bU6fewQdCySWBnk9Oe_JpByOa8/edit?gid=0#gid=0')
    worksheet = sh.sheet1

    # Pull data
    response = requests.get('https://fakestoreapi.com/products')
    df = pd.DataFrame(response.json())

    print(df.head())  # confirm data loaded correctly
    # Clean up the rating column so it's writable to sheets
    df['rating_score'] = df['rating'].apply(lambda x: x['rate'])
    df['rating_count'] = df['rating'].apply(lambda x: x['count'])
    df_clean = df[['id', 'title', 'price', 'category', 'rating_score', 'rating_count']]

    # Write to Google Sheet
    worksheet.clear()
    worksheet.update([df_clean.columns.tolist()] + df_clean.values.tolist())

    print("Sheet updated successfully")
schedule.every().day.at('08:00').do(run_pipeline)
while True:
    schedule.run_pending()
    time.sleep(60)
