Here is the raw content — select all of it and copy:

```
# News Headlines Web Scrapper

A lightweight Python script that scrapes article headlines from the BBC News India section and saves them to a local text file.

---

## Overview

This project demonstrates basic web scraping using Python. It sends an HTTP request to the [BBC Future – India](https://www.bbc.com/future/tags/india) page, parses the HTML to extract all `<h2>` headings, and writes them to `headlines.txt`.

---

## Features

- Fetches live headlines from BBC News (India tag)
- Parses HTML using BeautifulSoup
- Saves all extracted headings to a `.txt` file
- Prints the absolute file path and headline list to the console

---

## Project Structure

```
News-Headlines-Web-Scrapper/
├── main.py          # Core scraping script
├── headlines.txt    # Output file with scraped headlines
└── README.md
```

---

## Requirements

- Python 3.x
- [requests](https://pypi.org/project/requests/)
- [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)

Install dependencies:

```bash
pip install requests beautifulsoup4
```

---

## Usage

```bash
python main.py
```

The script will:
1. Scrape `<h2>` tags from `https://www.bbc.com/future/tags/india`
2. Print the path to `headlines.txt` and the list of headlines in the terminal
3. Write all headlines to `headlines.txt` in the same directory

---

## Sample Output (`headlines.txt`)

```
India's biggest airline cancels more than 200 flights after Microsoft outage
Race to find survivors as dozens feared trapped in India coal mine
Should India's bank customers be worried about their money?
Canada and India will cut or eliminate most bilateral tariffs, Carney says
...
```

---

## How It Works

1. **HTTP request** — `requests.get()` fetches the raw HTML of the BBC page.
2. **Parsing** — `BeautifulSoup` loads the HTML with Python's built-in `html.parser`.
3. **Extraction** — `soup.find_all(name="h2")` collects every `<h2>` element and `.getText()` strips the tags.
4. **File write** — The headlines list is written to `headlines.txt` with UTF-8 encoding.

---

## Limitations

- Scrapes only `<h2>` tags; non-headline `<h2>` elements (e.g. navigation labels) may be included.
- Targets a single BBC page; a site redesign or structure change will break the selector.
- No scheduling — run manually each time you want fresh headlines.

---

## Author

[sowmii7] (https://github.com/sowmii7)
```











