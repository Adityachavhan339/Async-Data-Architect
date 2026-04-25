OUTPUT: 
<img width="1366" height="768" alt="1000058736" src="https://github.com/user-attachments/assets/70dee29a-b55c-4322-bea2-34f962f508cd" />
<img width="1366" height="768" alt="1000058735" src="https://github.com/user-attachments/assets/b2eeca82-1184-47ae-9124-6c0608c0d426" />

# Async-Data-Architect
Async Data Architect: The Evolution of a Data Pipeline

This repository documents my progression from synchronous web scraping to high-performance asynchronous data engineering. It showcases the transition from basic automation to merging multi-source data streams into production-ready Excel reports.

This repository documents my progression from synchronous web scraping to high-performance asynchronous data engineering. It showcases the transition from basic automation to merging multi-source data streams into production-ready Excel reports.

🚀 The Three Stages of Development

1. Stealth Web Scraper (playwright_stealth_scraper.py)
Technical Focus: Synchronous Automation & Anti-Detection
Uses Playwright with Stealth headers to bypass bot detection.
Automates browser interactions (scrolling, pagination) to extract product data.
Implements initial Data Cleaning with Pandas and custom Excel formatting with Openpyxl.

2. Async Multi-Category ETL (async_category_fetcher.py)
Technical Focus: Asynchronous Optimization
Transitioned from synchronous requests to Httpx + Asyncio for faster data retrieval.
Processes multiple product categories concurrently, drastically reducing execution time.
Introduces Conditional Formatting (Color-coding prices) in Excel based on business logic.

3. The Grand Merge: 5-API Pipeline (multi_source_async_pipeline.py)
Technical Focus: Enterprise Data Orchestration
The flagship script of Chapter 1.
Simultaneously fetches and normalizes data from 5 different API endpoints (FakeStore and DummyJSON).
Data Normalization: Maps varying JSON structures into a unified DataFrame.
Automated File Management: Implements an automated directory structure (Backup, Normal Data, Pro Data) using os and shutil.
Advanced Styling: Dynamic Excel styling with frozen panes, bold headers, and price-tiered color coding.

🛠️ Tech Stack
Language: Python 3.10+
Concurrency: asyncio, httpx
Automation: playwright, playwright-stealth
Data Analysis: pandas
Reporting: openpyxl (Conditional Formatting, Workbook Management)
System: os, shutil (File System Orchestration)

📊 Sample Output
The final scripts generate a "PRO" Excel report with the following features:
Green: Low-cost items ($ < 400)
Yellow: Mid-range items ($400 - $700)
Red: High-value items ($ > 700)
Organized Folders: Automatic archival of raw vs. processed data.

🧬 Evolution Note
"This repository represents 30 days of intensive evolution. I started with simple command-line scripts and moved into building asynchronous pipelines capable of handling real-world data complexity."
