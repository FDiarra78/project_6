import pandas as pd

# Загружаем данные
df = pd.read_csv(r'C:\Users\Huawei\Downloads\wild_boars.csv')

print("\n" + "=" * 60)
print("RÉSULTATS POUR CHAQUE COLONNE NUMÉRIQUE")
print("=" * 60)

# Créer le fichier
with open(r'C:\Users\Huawei\Downloads\дисперсия_отклонение_вариация.txt', 'w', encoding='utf-8') as fichier:
    fichier.write("ДИСПЕРСИЯ, СТАНДАРТНОЕ ОТКЛОНЕНИЕ, КОЭФФИЦИЕНТ ВАРИАЦИИ\n")
    fichier.write("-" * 55 + "\n")
    
    for col in df.columns:
        if df[col].dtype in ['int64', 'float64']:
            var = df[col].var()
            std = df[col].std()
            cv = (std / df[col].mean()) * 100
            
            # AFFICHAGE À L'ÉCRAN
            print(f"\n{col}:")
            print(f"   Variance = {var:.2f}")
            print(f"   Écart-type = {std:.2f}")
            print(f"   CV = {cv:.2f}%")
            
            # ÉCRITURE DANS LE FICHIER
            fichier.write(f"{col} | Variance: {var:.2f} | Std: {std:.2f} | CV: {cv:.2f}%\n")

print("\n" + "=" * 60)
print("✓ Fichier créé avec succès !")
print("=" * 60)

# Lire et afficher le fichier
print("\n--- LECTURE DU FICHIER ---")
with open(r'C:\Users\Huawei\Downloads\дисперсия_отклонение_вариация.txt', 'r', encoding='utf-8') as f:
    for ligne in f:
        print(ligne.strip())