import pandas as pd 

# Membaca file yang baru didownload 
df = pd.read_csv('iris.csv') 

# Menampilkan 5 baris pertama 
print("--- 5 Data Pertama ---") 
print(df.head()) 

# Menampilkan jumlah tiap jenis bunga 
print("\n--- Jumlah per Spesies ---") 
print(df['species'].value_counts())
