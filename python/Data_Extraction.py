import pandas as pd
import os
import openpyxl

file_path=r"D:\Indian_Digital_Payments_Analytics\Raw_Files"
output_path=r"D:\Indian_Digital_Payments_Analytics\Cleaned_Files"
files=os.listdir(file_path)
print(files)
os.makedirs(output_path,exist_ok=True)
# store each data frame
dataframes=[]
for file in files:
    path=os.path.join(file_path,file)
    df=pd.read_excel(path)
    # clean numeric column
    for col in ['Volume (In Mn.)', 'Value (In Cr.)']:
         df[col]=(
              df[col].astype(str).str.replace(',','',regex=False).str.strip()
         )
         df[col]=pd.to_numeric(df[col],errors="coerce")
    dataframes.append(df)

#     print("\nFile_name:",file)
#     print("shape:",df.shape)
#     print("column:",df.columns.to_list())
#     print(df.head())
#     print("DataTypes:",df.dtypes)
#     print("missing values :", df.isnull().sum())
#     print("Duplicates:",df.duplicated().sum())

     # combine all dataframe
final_df=pd.concat(dataframes,ignore_index=True)
final_df["Month"]=pd.to_datetime(
     final_df["Month"],format="%B-%Y"
)
# sort from oldest to newest
final_df=final_df.sort_values('Month').reset_index(drop=True)
final_df=final_df.rename(columns={
     'Month': 'month',
    'No. of Banks live on UPI': 'banks_live',
    'Volume (In Mn.)': 'transaction_volume_mn',
    'Value (In Cr.)': 'transaction_value_cr'
})
# check for missing months
expected_months=pd.date_range(
     start=final_df['month'].min(),
     end=final_df['month'].max(),
     freq="MS"
)
missing_month=expected_months.difference(final_df['month'])
print("\nCombined Data:")
print(final_df.head())
print(final_df.columns.to_list())
print("\nShape:",final_df.shape)
print("\n Datatype:",final_df.dtypes)
print("\n Duplicates:",final_df["month"].duplicated().sum())
print("\n Missing values:",final_df.isnull().sum())
print("\n Missing month:",missing_month)
print("\n Total Missing month:",len(missing_month))

# export the cleaned data to CSV 
final_df.to_csv(
     os.path.join(output_path,'upi_cleaneddata.csv'),
     index=False
)
print("Cleaned csv file saved successfully")