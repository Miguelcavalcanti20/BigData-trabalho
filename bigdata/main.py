import pandas as pd

# lendo base de dados
df = pd.read_csv("dados.csv")

print("DADOS:")
print(df)

print("\nTOTAL POR CATEGORIA:")

resultado = df.groupby("categoria")["valor"].sum()

print(resultado)