import pandas as pd

def csv_to_excel(FILE_PATH):
  #read cvs
  df_new = pd.read_csv(FILE_PATH)

  # saving xlsx file
  GFG = pd.ExcelWriter('Names.xlsx')
  df_new.to_excel(GFG, index=False)
  GFG.close()

try:
    csv_to_excel("disk_usage.csv")
    print("File Created")
except:
    print("Something wrong")