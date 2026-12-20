import os
import sys

import pandas as pd
import requests
from dotenv import load_dotenv

from llm_summarizer import summarize_news

load_dotenv()


def main():
    news_api_key = os.environ["NEWSDATA_API_KEY"]

    try:
        request_url = "https://newsdata.io/api/2/news"
        response = requests.get(
            request_url,
            params={"apikey": news_api_key, "language": "en"},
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
                    "PublicationDate": item.get("published_at"),
                }
                for item in news
            ]
        )

        if news_df.empty:
            print("No news found, nothing to summarize.")
            sys.exit(0)

        os.makedirs("output", exist_ok=True)
        news_df.to_csv("output/news.csv", index=False)
    except requests.RequestException as ex:
        print(f"Request failed: {ex}")
        sys.exit(1)
    except (KeyError, ValueError) as ex:
        print(f"Unexpected response format: {ex}")
        sys.exit(1)

    summarize_news(news_df)


if __name__ == "__main__":
    main()
