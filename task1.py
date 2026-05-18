import pandas as pd

# Вхідні дані
P = 220000
r1 = 3.6 / 100
r2 = 5.1 / 100
n = 6

# Кількість півріч
m = 2
N = n * m

# Ефективна ставка за півроку
i = ((1 + r2 / m) ** m) - 1

# Розмір внеску у фонд
R = P * i / ((1 + i) ** N - 1)

data = []

fund = 0

for period in range(1, N + 1):

    # Відсотки за позикою
    loan_interest = P * r1 / m

    # Нарахування на фонд
    fund_interest = fund * i

    # Новий накопичений фонд
    fund = fund + fund_interest + R

    # Ануїтет
    annuity = loan_interest + R

    data.append([
        period,
        round(loan_interest, 2),
        round(R, 2),
        round(annuity, 2),
        round(fund, 2)
    ])

# Таблиця
df = pd.DataFrame(data, columns=[
    "Період",
    "Відсотки за позику",
    "Розмір внеску",
    "Ануїтет",
    "Накопичений внесок у фонд"
])

# Рядок сум
df.loc[len(df)] = [
    "Сума",
    round(df["Відсотки за позику"].sum(), 2),
    round(df["Розмір внеску"].sum(), 2),
    round(df["Ануїтет"].sum(), 2),
    round(df["Накопичений внесок у фонд"].iloc[-1], 2)
]

# Вивід
print(df.to_string(index=False))