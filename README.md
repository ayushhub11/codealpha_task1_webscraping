# CodeAlpha Data Analytics Internship - Task 1

## Web Scraping

This project was completed as part of the CodeAlpha Data Analytics Internship.

### Objective
The objective of this task is to extract useful data from a public website using Python web scraping techniques and create a structured dataset for analysis.

### Website Used
Books to Scrape

### Data Collected
The following information was extracted:
- Book Name
- Price
- Rating

A total of 40 books were scraped from 2 pages of the website.

### Tools & Technologies
- Python
- Requests
- BeautifulSoup
- Pandas
- Microsoft Excel

### Process
1. Sent HTTP requests to access the website.
2. Parsed the HTML using BeautifulSoup.
3. Identified the HTML elements containing book information.
4. Extracted book names, prices, and ratings.
5. Handled pagination to scrape data from 2 pages.
6. Stored the extracted data using Pandas.
7. Cleaned the price and rating columns.
8. Exported the final dataset to CSV and Excel formats.
9. Formatted the Excel dataset for better readability.

### Project Files
- `scraper.py` - Python web scraping script
- `books_40_clean.csv` - Cleaned CSV dataset
- `books_40_clean.xlsx` - Formatted Excel dataset
- `requirements.txt` - Required Python libraries

### Result
Successfully created a structured dataset containing information about 40 books collected through web scraping.