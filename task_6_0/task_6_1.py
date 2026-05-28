import pandas as pd

# Utiliser le chemin complet du fichier
df = pd.read_csv(r'C:\Users\Huawei\Downloads\wild_boars.csv')

print("Столбец с длиной клыков:")
print(df['tusk_length_cm'])

min_tusk = df['tusk_length_cm'].min()
max_tusk = df['tusk_length_cm'].max()

print(f"\nСамые короткие клыки: {min_tusk} см")
print(f"Самые длинные клыки: {max_tusk} см")