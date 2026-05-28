import pandas as pd

# Загружаем данные
df = pd.read_csv(r'C:\Users\Huawei\Downloads\wild_boars.csv')

# Séparer par sexe
males = df[df['gender'] == 'Male']
females = df[df['gender'] == 'Female']

# Calculer les coefficients de variation
cv_males = (males['tusk_length_cm'].std() / males['tusk_length_cm'].mean()) * 100
cv_females = (females['tusk_length_cm'].std() / females['tusk_length_cm'].mean()) * 100

# Afficher
print(f"Coefficient de variation - Mâles (самцы): {cv_males:.2f} %")
print(f"Coefficient de variation - Femelles (самки): {cv_females:.2f} %")

# Sauvegarder
with open(r'C:\Users\Huawei\Downloads\коэффициент_вариации_клыки.txt', 'w', encoding='utf-8') as f:
    f.write("КОЭФФИЦИЕНТ ВАРИАЦИИ ПО ДЛИНЕ КЛЫКОВ\n")
    f.write("-" * 40 + "\n")
    f.write(f"Male (самцы): {cv_males:.2f} %\n")
    f.write(f"Female (самки): {cv_females:.2f} %\n")

print("\n✓ Файл 'коэффициент_вариации_клыки.txt' создан")