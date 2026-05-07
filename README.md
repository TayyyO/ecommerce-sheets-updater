# Automated E-Commerce Data — Google Sheets Updater

A personal Python project built to understand how to connect a data pipeline 
directly to Google Sheets using the Google API.

## What It Does
Pulls live product data from a public e-commerce API, cleans and transforms it 
using pandas, and automatically writes a fresh dataset into a personal Google 
Sheet on a daily schedule.

## Why I Built It
I wanted to understand the full authentication and writing pattern behind 
automated Google Sheets integrations — a common pattern in e-commerce analytics 
reporting pipelines.

## Tools & Libraries
- Python
- requests — API calls
- pandas — data transformation and cleaning
- gspread — Google Sheets integration
- google-auth — Google service account authentication
- schedule — automated scheduling

## How It Works
1. Pulls all products from fakestoreapi.com
2. Cleans the data — extracts rating score and count from nested JSON
3. Selects and formats relevant columns
4. Clears the existing sheet and writes fresh data
5. Repeats daily on a schedule

## How To Run
1. Clone the repo
2. Install dependencies: `pip install requests pandas gspread google-auth schedule`
3. Set up a Google Cloud service account and download credentials as `creds.json`
4. Share your Google Sheet with the service account email
5. Add your Google Sheet URL to the script
6. Run: `python pipeline_3.py`

## Note
`creds.json` is excluded from this repo via `.gitignore` — 
you will need to generate your own Google Cloud credentials to run this project.