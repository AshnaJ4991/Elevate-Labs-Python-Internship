# News Headlines Web Scraper

A basic web scraper I made in Python for Task 3 of my Elevate Labs internship. It gets the top headlines from Hacker News and saves them in a text file.

## What I used
- Python
- `requests` to get the webpage HTML
- `BeautifulSoup` to find the headlines

## Files
- `scraper.py` - Python code to scrape headlines
- `headlines.txt` - Text file where the headlines are saved

## How to run
1. Install the libraries:
   ```bash
   pip install requests beautifulsoup4


### 3. Run & Push Commands
VS Code terminal mein ye commands ek-ek karke chalayein:

```bash
cd Task3
pip install requests beautifulsoup4
python scraper.py
cd ..
git add .
git commit -m "Add Task 3 web scraper"
git push
