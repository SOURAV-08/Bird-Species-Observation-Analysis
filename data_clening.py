import pandas as pd
import os

# 1. List the exact filenames from your screenshot
files_to_combine = [
    r"E:\DA-LABMENTIX\Second Project\Bird_Monitoring_Data_FOREST.XLSX", 
    r"E:\DA-LABMENTIX\Second Project\Bird_Monitoring_Data_GRASSLAND.XLSX"
]

all_data = []

# 2. Start the loop
for file in files_to_combine:
    print(f"Opening file: {file}")
    
    # Load the file to get all sheet names inside it
    excel_obj = pd.ExcelFile(file)
    
    for sheet in excel_obj.sheet_names:
        # Read the specific sheet
        df_sheet = pd.read_excel(file, sheet_name=sheet)
        
        # Add a column so we know if the bird was in Forest or Grassland
        # This is very important for your later analysis!
        df_sheet['Ecosystem_Source'] = "Forest" if "FOREST" in file else "Grassland"
        
        all_data.append(df_sheet)

# 3. Combine everything into one "Master" table
df_master = pd.concat(all_data, ignore_index=True)

# 4. Check the result
print("\n--- Project Update ---")
print(f"Total rows collected: {df_master.shape[0]}")
print(f"Total columns: {df_master.shape[1]}")
print("\nFirst 5 rows of your combined data:")
print(df_master.head())

# 1. Check for missing values in each column

print("\n--- Missing Values Count ---")
missing_info = df_master.isnull().sum()
print(missing_info[missing_info > 0]) # Only show columns that have missing data

# 2. Check for duplicate rows
duplicate_count = df_master.duplicated().sum()
print("\n Total Duplicate Rows Found: {duplicate_count}")

# 3. Get a summary of data types (to see if dates/numbers are correct)
print("\n---Data Type Summary---")
print(df_master.info())

# Handle missing categorical data (Fill with "Unknown" or "Not Recorded")
df_master['Sex'] = df_master['Sex'].fillna('Unknown')
df_master['Distance'] = df_master['Distance'].fillna('Unknown')
df_master['Site_Name'] = df_master['Site_Name'].fillna('Not Recorded')
df_master['Previously_Obs'] = df_master['Previously_Obs'].fillna('False')

# Remove rows with critical missing ID info (only 33 rows)
df_master = df_master.dropna(subset=['AcceptedTSN', 'ID_Method'])

# Remove Duplicate Rows
initial_count = len(df_master)
df_master = df_master.drop_duplicates()
final_count = len(df_master)


print(f"Cleaning Complete!")
print(f"Removed {initial_count - final_count} duplicate rows.")
print(f"Remaining rows for analysis: {len(df_master)}")


# Convert Start_Time to just the time part (HH:MM)
df_master['Start_Time'] = pd.to_datetime(df_master['Start_Time'], errors='coerce').dt.time

# Create a 'Month' and 'Hour' column for easier charting later
df_master['Month'] = df_master['Date'].dt.month_name()
df_master['Hour'] = pd.to_datetime(df_master['Start_Time'], format='%H:%M:%S', errors='coerce').dt.hour

print("Date and Time features created.")

#df_master.to_csv("Bird_Observations", index=False)





'''import pandas as pd 

# List both of your main files
files = ["Bird_Monitoring_Data_FOREST.XLSX","Bird_Monitoring_Data_GRASSLAND.XLSX"]

all_data_frames = []

for file in files:
    print(f"--- Processing File: {file} ---")
    excel_file = pd.ExcelFile(file)

    for name in excel_file.sheet_names:
        # Read each sheet (ANTI, CATO, etc.)
        sheet_data = pd.read_excel(file, sheet_name=name)

        # Add a column to remember which file it came from (Optional but helpful)
        sheet_data['Source File'] = file

        all_data_frames.append(sheet_data)

# Combine everything into a mster table
df_master = pd.concat(all_data_frames, ignore_index=True)
print(f"Success! Master dataset created with {len(df_master)} rows.")'''