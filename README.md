# Macy's Web Scraping Project

## Overview
This project is a web scraping tool designed to extract product details from Macy's website, specifically targeting the men's boots category. The script uses Selenium and BeautifulSoup to gather data such as product badges, titles, descriptions, prices, ratings, and offers. The extracted data is saved in both CSV and Excel formats for further analysis.

## Features
- Scrapes product details including:
  - Badges
  - Titles
  - Descriptions
  - Previous and current prices
  - Ratings
  - Offers
- Saves the data in:
  - CSV format
  - Excel format

## Requirements
The project requires the following Python packages:
- attrs==25.4.0
- beautifulsoup4==4.14.3
- certifi==2025.11.12
- charset-normalizer==3.4.4
- et_xmlfile==2.0.0
- exceptiongroup==1.3.1
- h11==0.16.0
- idna==3.11
- numpy==2.2.6
- openpyxl==3.1.5
- outcome==1.3.0.post0
- pandas==2.3.3
- PySocks==1.7.1
- python-dateutil==2.9.0.post0
- pytz==2025.2
- requests==2.32.5
- selenium==4.39.0
- six==1.17.0
- sniffio==1.3.1
- sortedcontainers==2.4.0
- soupsieve==2.8.1
- trio==0.32.0
- trio-websocket==0.12.2
- typing_extensions==4.15.0
- tzdata==2025.3
- urllib3==2.6.2
- websocket-client==1.9.0
- wsproto==1.3.2

You can install these dependencies using the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

## Usage
1. Ensure you have Google Chrome installed on your system.
2. Install the required Python packages using the command above.
3. Run the script:
   ```bash
   python myces.py
   ```
4. The script will scrape data from Macy's website and save it as `myces.csv` and `mycev.xlsx` in the project directory.

## Notes
- The script uses a headless Chrome browser for scraping.
- Random delays are added between requests to mimic human behavior and avoid detection.

## Disclaimer
This project is for educational purposes only. Ensure you comply with Macy's terms of service and scraping policies before using this tool.