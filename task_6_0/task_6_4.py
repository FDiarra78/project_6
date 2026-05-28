import pandas as pd

# Загружаем данные
df = pd.read_csv(r'C:\Users\Huawei\Downloads\wild_boars.csv')

# Ouvrir le fichier
fichier = open(r'C:\Users\Huawei\Downloads\модальные_значения.txt', 'w', encoding='utf-8')
fichier.write("МОДАЛЬНЫЕ ЗНАЧЕНИЯ\n")
fichier.write("-" * 25 + "\n")

# Pour chaque colonne
for colonne in df.columns:
    mode_result = df[colonne].mode()
    
    if len(mode_result) > 0:
        valeur = mode_result.iloc[0]
        # Chaque ligne commence par le nom du paramètre
        fichier.write(f"{colonne} {valeur}\n")
    else:
        fichier.write(f"{colonne} Нет данных\n")

fichier.close()
print("✓ Файл 'модальные_значения.txt' создан")

# Afficher le contenu du fichier
print("\n--- Contenu du fichier ---")
with open(r'C:\Users\Huawei\Downloads\модальные_значения.txt', 'r', encoding='utf-8') as f:
    print(f.read())