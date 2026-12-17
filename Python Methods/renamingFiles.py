from pathlib import Path
import openpyxl

#col, change file path accordingly
folder = Path(r"C:\Users\john\Downloads\col to add")
name_base = "Collateral Balances Col_"
for file_path in folder.glob("*.xlsx"):
    # Load workbook and read cell A1
    wb = openpyxl.load_workbook(file_path, read_only=True)
    sheet = wb.active
    A1 = sheet["A4"].value
    print(A1)
    A2 = A1.split(',')[1].strip()
    print(A2)
    date = A2[-10:]
    print(date)
    new_name = name_base + date
   
    wb.close()  #Must close the file before renaming it on Windows
   
    if new_name:
        target_path = folder / f"{new_name}.xlsx"
        file_path.rename(target_path)
