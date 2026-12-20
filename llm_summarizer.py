import json
import os

from anthropic import (
    Anthropic,
    APIConnectionError,
    APIError,
    APIStatusError,
    RateLimitError,
)
from dotenv import load_dotenv

load_dotenv()
llm_api_key = os.environ["LLM_API_KEY"]


def summarize_news(news_df) -> None:
    try:
        client = Anthropic(api_key=llm_api_key)
        news = []

        for row in news_df.itertuples():
            new = {
                "Title": row.Title,
                "Description": row.Description,
                "PublicationDate": row.PublicationDate,
            }
            news.append(new)

        message = client.messages.create(
            max_tokens=1024,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Summarize the news given in the following json string",
                        },
                        {"type": "text", "text": json.dumps(news)},
                    ],
                }
            ],
            model="claude-sonnet-5-5",
        )

        summary = message.content[0].text
        with open("output/summary.txt", "w", encoding="utf-8") as file:
            file.write(summary)
    except RateLimitError as err:
        print(f"Anthropic API Rate Limit Error - {err}")
    except APIStatusError as err:
        print(f"Anthropic API Status Error - {err}")
    except APIConnectionError as err:
        print(f"Anthropic API Connection Error - {err}")
    except APIError as err:
        print(f"Anthropic API Error - {err}")
