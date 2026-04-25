import asyncio
import httpx
import pandas as pd
import os
import shutil
import openpyxl
from openpyxl.styles import PatternFill
from openpyxl.formatting.rule import CellIsRule


async def get_info(client,category):
   try:
       url = f"https://fakestoreapi.com/products/category/{category}"
       response = await client.get(url, params={'limit': 1000})
       return response.json()
   except Exception as e:
       print(f"Error {e}")
       return []
  
async def get_data():
   categories = ["electronics", "jewelery", "men's clothing", "women's clothing" ]
  
   async with httpx.AsyncClient() as client:
       tasks = [get_info(client,catalog)for catalog in categories]
       results = await asyncio.gather(*tasks)

       all_products = [product for sublist in results for product in sublist]

       mixing_data = pd.json_normalize(all_products)

       data = mixing_data[['title','category','price','image','rating.rate','rating.count']]
       data.columns = ["Name","Category","Price","Image_url","Rating", "Review_Count"]

       data["Price"] = data["Price"].fillna("Not Found")
       clean_data = data.dropna(subset=["Name"])
       sorted_data = clean_data.sort_values(by=["Price"],ascending=True)

       sorted_data.to_csv("Raw_Sorted_Data.csv",index=False)
       os.makedirs("Backup Of Day",exist_ok=True)
       shutil.move("Raw_Sorted_Data.csv",os.path.join("Backup Of Day","Raw_Sorted_Data.csv"))

       sorted_data.to_excel("Sorted_Data.xlsx",index=False)
       os.makedirs("Normal Sorted Data",exist_ok=True)

       print("Starting Styling..")

       wb = openpyxl.load_workbook("Sorted_Data.xlsx")

       ws = wb.active

       ws.freeze_panes = "A2"

       from openpyxl.styles import Font
       header_font = Font(bold=True)

       for cell in ws[1]:
           cell.font = header_font

       green_fill = PatternFill(start_color="00FF00",end_color="00FF00",fill_type="solid")
       yellow = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
       red_fill = PatternFill(start_color="FF0000",end_color="FF0000",fill_type="solid")

       cell_range = f"C2:C{ws.max_row}"
       ws.conditional_formatting.add(cell_range, CellIsRule(operator='greaterThan',formula=['700'],fill=red_fill))
       ws.conditional_formatting.add(cell_range, CellIsRule(operator='between', formula=['400', '700'], fill=yellow))
       ws.conditional_formatting.add(cell_range, CellIsRule(operator='lessThan',formula=['400'],fill=green_fill))

       wb.save("PRO_Sorted_Data_R.xlsx")
       print("Styling Completed..")

       shutil.move("Sorted_Data.xlsx",os.path.join("Normal Sorted Data","Sorted_Data.xlsx"))
       os.makedirs("Pro Data",exist_ok=True)
       shutil.move("PRO_Sorted_Data_R.xlsx",os.path.join("Pro Data","PRO_Sorted_Data_R.xlsx"))
       print("Operation Completed..Finishing Up Files.")


if __name__ == "__main__":
   asyncio.run(get_data())
