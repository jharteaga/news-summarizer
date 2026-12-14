import pandas as pd
import requests
import os
import sys
from dotenv import load_dotenv

load_dotenv()

def main():
    api_key = os.environ["NEWSDATA_API_KEY"]

    try:
        request_url = "https://newsdata.io/api/2/news"
        response = requests.get(
            request_url,
            params={"apikey": api_key, "language": "en"},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        news = data.get("results", [])

        news_df = pd.DataFrame(
            [
                {
                    "Id": item.get("id"),
                    "Title": item.get("title"),
                    "Description": item.get("meta_description"),
                    "URL": item.get("url"),
                    "Publication Date": item.get("published_at"),
                }
                for item in news
            ]
        )

        os.makedirs("output", exist_ok=True)
        news_df.to_csv("output/news.csv", index=False)
    except requests.RequestException as ex:
        print(f"Request failed: {ex}")
        sys.exit(1)
    except (KeyError, ValueError) as ex:
        print(f"Unexpected response format: {ex}")
        sys.exit(1)


if __name__ == "__main__":
    main()
