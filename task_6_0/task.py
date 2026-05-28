import pandas as pd

# Загружаем данные
df = pd.read_csv(r'C:\Users\Huawei\Downloads\wild_boars.csv')

# Разделяем по полу
males = df[df['gender'] == 'Male']
females = df[df['gender'] == 'Female']

# Функция для IQR
def iqr(data, column):
    q1 = data[column].quantile(0.25)
    q3 = data[column].quantile(0.75)
    return q3 - q1

# Calcul des IQR
iqr_males = iqr(males, 'length_cm')
iqr_females = iqr(females, 'length_cm')

# Sauvegarde dans un fichier
with open(r'C:\Users\Huawei\Downloads\iqr_по_полу.txt', 'w', encoding='utf-8') as f:
    f.write("Male\n")
    f.write(f"{iqr_males:.1f}\n")
    f.write("Female\n")
    f.write(f"{iqr_females:.1f}\n")

print("✓ Файл 'iqr_по_полу.txt' créé")

# Afficher les résultats
print(f"\nIQR pour les mâles (Male) : {iqr_males:.1f} cm")
print(f"IQR pour les femelles (Female) : {iqr_females:.1f} cm")