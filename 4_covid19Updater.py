import requests
from plyer import notification
import json
import time

def updates():
    print("Fetching COVID-19 data...")
    r = requests.get("https://disease.sh/v3/covid-19/all")
    data = r.json()
    # total covid-119 cases, Death, Recovered cases data
    text = (
        f"Total Cases: {data['cases']:,}\n"
        f"Total Deaths: {data['deaths']:,}\n"
        f"Recovered: {data['recovered']:,}"
    ) 

    print("Data fetched! Sending notification:\n" + text)

    while True:
        notification.notify(
            title="Covid-19 Updates",
            message=text,
            timeout=10
        )
        print("Notification sent. Waiting...")
        time.sleep(10)

if __name__ == "__main__":
    updates()
       


