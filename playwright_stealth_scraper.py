from playwright.sync_api import sync_playwright
from playwright_stealth import stealth
from playwright_stealth import Stealth
import pandas as pd
import os
import shutil
import openpyxl

with sync_playwright() as p:
   stealth = Stealth()
  
   print("Opening Browser..")
   browser = p.chromium.launch(headless=True)

   context = browser.new_context( user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
   viewport={'width': 1366, 'height': 768},extra_http_headers={'Accept-Language': 'en-IN,en-GB;q=0.9,en-US;q=0.8,en;q=0.7'})

   page = context.new_page()
  
   print("Applying Stealth..")
   stealth.apply_stealth_sync(page)

   console_worthless_data = []

   for page_num in range(3,10):
       try:
           print(f"Scrapping Page No: {page_num}")
           url = f"https://gameloot.in/product-category/consoles/page/{page_num}/"

           page.goto(url)
           for i in range(3):
               page.mouse.wheel(0, 2000)
               page.wait_for_timeout(1000)

           console_names = page.get_by_role("heading").all()

           print(f"Total Found Products:{len(console_names)}")

           for consoles in console_names:
               name = consoles.inner_text()
                      
               if len(name) > 15 and "INFORMATION" not in name and "BUY CONSOLES" not in name and "GET THE APP" not in name:
                   price = "Price Not Found"

                   console_worthless_data.append({"Name": name,"Price": price})
       except Exception as e:
           print(e)

   print("Closing Browser..")
   browser.close()

print("Worthless Data Saving..")
raw_data = pd.DataFrame(console_worthless_data)

raw_data.to_csv("Raw_Worthless_Data.csv",index=False)

print("Making Worthless To PRO Worthless..")
raw_data.to_excel("Raw_Worthless_Data.xlsx")

wb = openpyxl.load_workbook("Raw_Worthless_Data.xlsx")

ws = wb.active

ws.freeze_panes = "A2"

from openpyxl.styles import Font
header_font = Font(bold=True)

wb.save("PRO_Raw_Worthless_Data.xlsx")

print("Worthless Job Done!")

