# Reading a CSV file 
df_csv = pd.read_csv('sample.csv')  # Replace 'sample.csv' with your file path 
print("DataFrame from CSV:") 
print(df_csv) 
 
# Reading a JSON file 
df_json = pd.read_json('sample.json')  # Replace 'sample.json' with your file path 
print("\nDataFrame from JSON:") 
print(df_json)