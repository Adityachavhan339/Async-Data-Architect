import asyncio
import httpx
import shutil
import os
import pandas as pd
import openpyxl
from openpyxl.styles import PatternFill
from openpyxl.formatting.rule import CellIsRule

async def fakestore(client):
   url = "https://fakestoreapi.com/products/category/electronics"
   response = await client.get(url)
   data = response.json()

   data_FK = pd.json_normalize(data)

   dataFK = data_FK[['title', 'category', 'price', 'rating.count']].copy()
   dataFK.columns = ['Name', 'Category', 'Price', 'Review_Count']

   dataFK['Source'] = 'FakeStore'
   return dataFK

async def dummyjson(client):
   url = "https://dummyjson.com/products/category/mobile-accessories"
   response = await client.get(url)
   data = response.json()['products']

   clean_data = pd.DataFrame(data)

   clean_data['Review_Count'] = clean_data['reviews'].apply(lambda x: len(x) if isinstance(x, list) else 0)

   clean_data = clean_data[['title', 'category', 'price','Review_Count']]
   clean_data.columns = ['Name', 'Category', 'Price', 'Review_Count']
   clean_data['Source'] = "DummyJson"
   return clean_data

async def dummyjson2(client):
   url = "https://dummyjson.com/products/category/laptops"
   response = await client.get(url)
   data = response.json()['products']

   clean_data2 = pd.DataFrame(data)

   clean_data2['Review_Count'] = clean_data2['reviews'].apply(lambda x: len(x) if isinstance(x, list) else 0)

   clean_data2 = clean_data2[['title', 'category', 'price','Review_Count']]
   clean_data2.columns = ['Name', 'Category', 'Price', 'Review_Count']
   clean_data2['Source'] = "DummyJson"
   return clean_data2

async def dummyjson3(client):
   url = "https://dummyjson.com/products/category/smartphones"
   response = await client.get(url)
   data = response.json()['products']

   clean_data3 = pd.DataFrame(data)
   clean_data3['Review_Count'] = clean_data3['reviews'].apply(lambda x: len(x) if isinstance(x, list) else 0)
   clean_data3 = clean_data3[['title', 'category', 'price','Review_Count']]
   clean_data3.columns = ['Name', 'Category', 'Price', 'Review_Count']
   clean_data3['Source'] = "DummyJson"
   return clean_data3

async def fakestore2(client):
   url = "https://fakestoreapi.com/products/category/jewelery"
   response = await client.get(url)
   data = response.json()

   data_FK2 = pd.json_normalize(data)

   data_FK2 = data_FK2[['title', 'category', 'price', 'rating.count']].copy()
   data_FK2.columns = ['Name', 'Category', 'Price', 'Review_Count']

   data_FK2['Source'] = 'FakeStore'
   return data_FK2

async def main():
   async with httpx.AsyncClient() as client:
       results = await asyncio.gather(fakestore(client),dummyjson(client),dummyjson2(client),dummyjson3(client),fakestore2(client))

       get_data = pd.concat(results,ignore_index=True)

       get_data["Price"] = get_data['Price'].fillna(0)

       get_data = get_data.dropna(subset=["Name"])

       final_data = get_data.sort_values(by="Price",ascending=True)

       final_data.to_csv("Raw_Sorted_Data.csv",index=False)
       os.makedirs("Backup Of Day",exist_ok=True)
       shutil.move("Raw_Sorted_Data.csv",os.path.join("Backup Of Day","Raw_Sorted_Data.csv"))

       final_data.to_excel("Sorted_Data.xlsx",index=False)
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
  asyncio.run(main())


