# News Summarizer

A small Python CLI that fetches the latest English-language news from [NewsData.io](https://newsdata.io/) and summarizes it with the [Claude API](https://docs.anthropic.com/).

One command gives you a CSV of the raw articles and a readable summary of the day's news.

## How it works

```
NewsData.io API  ->  pandas DataFrame  ->  output/news.csv
                                |
                                v
                      Claude (one request)  ->  output/summary.txt
```

1. `main.py` requests the latest English articles from NewsData.io.
2. The results are loaded into a DataFrame (`Id`, `Title`, `Description`, `URL`, `PublicationDate`) and saved to `output/news.csv`.
3. `llm_summarizer.py` sends each article's title, description and publication date to Claude as JSON, in a single request.
4. Claude's summary is saved to `output/summary.txt`.

If the API returns no articles, the script exits cleanly without writing a file or calling Claude.

## Requirements

- Python 3.11+
- A [NewsData.io](https://newsdata.io/) API key
- An [Anthropic](https://console.anthropic.com/) API key

## Setup

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd news-summarizer

# 2. Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
NEWSDATA_API_KEY=your_newsdata_key
LLM_API_KEY=your_anthropic_key
```

`.env` and `output/` are listed in `.gitignore`, so your keys and results are not committed.

## Usage

```bash
python main.py
```

Output files:

| File                 | Contents                                                             |
| -------------------- | -------------------------------------------------------------------- |
| `output/news.csv`    | Raw articles: `Id`, `Title`, `Description`, `URL`, `PublicationDate` |
| `output/summary.txt` | Claude's summary of all the articles                                 |

### Example output

`output/summary.txt`:

```text
**News Summary (December 20, 2026)**

**Entertainment and culture**
- **Justin Timberlake:** The director of the four-part Apple TV+ documentary
  *Timberlake* says he was deeply affected by it...

**Business and markets**
- **Indian markets outlook:** Indian equities are expected to be cautious next week...
```

The exact content changes with every run, because the news does.

## Configuration

| Setting            | Where                               | Default                                                 |
| ------------------ | ----------------------------------- | ------------------------------------------------------- |
| News language      | `params` in `main.py`               | `en`                                                    |
| Claude model       | `model` in `llm_summarizer.py`      | `claude-sonnet-5-5`                                     |
| Summary length cap | `max_tokens` in `llm_summarizer.py` | `1024`                                                  |
| Prompt             | `text` in `llm_summarizer.py`       | "Summarize the news given in the following json string" |

## Error handling

| Situation                                                | Behavior                                                       |
| -------------------------------------------------------- | -------------------------------------------------------------- |
| News request fails (network, HTTP error, timeout)        | Prints `Request failed: ...` and exits with code 1             |
| Unexpected news response format                          | Prints `Unexpected response format: ...` and exits with code 1 |
| No articles returned                                     | Prints a message and exits with code 0                         |
| Claude rate limit, status, connection or other API error | Prints a specific `Anthropic API ... Error` message            |
| Missing `NEWSDATA_API_KEY` or `LLM_API_KEY`              | Raises `RequestException` at startup                           |

## Project structure

```
news-summarizer/
├── main.py              # Fetches news, saves the CSV, triggers the summary
├── llm_summarizer.py    # Builds the prompt, calls Claude, saves the summary
├── requirements.txt
├── .env                 # Your API keys (not committed)
└── output/              # Generated files (not committed)
```

## Troubleshooting

- **`RequestException: 'LLM_API_KEY'`**: the key is missing from `.env`, or you're running from a different folder. Run from the project root.
- **Empty or short summary**: raise `max_tokens`, or check `output/news.csv` for missing descriptions.
- **NewsData.io errors or `429`**: the free plan has daily request limits. Wait or check your usage in their dashboard.
