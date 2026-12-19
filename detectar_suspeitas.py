import pandas as pd

clientes = pd.read_csv("clientes.csv")
transacoes = pd.read_csv("transacoes.csv")
print(clientes.shape, transacoes.shape)

df = transacoes.merge(clientes, on="cliente_id")
df["data_transacao"] = pd.to_datetime(df["data_transacao"])
df["hora"] = df["data_transacao"].dt.hour
print(df.shape)

df["fora_da_cidade"] = df["cidade_transacao"] != df["cidade_cliente"]
df["madrugada"] = df["hora"].between(0, 5)
df["negada"] = df["status"] == "Negada"
print(df["fora_da_cidade"].sum(), df["madrugada"].sum(), df["negada"].sum())

df["valor_alto"] = df["valor"] > 1500
df["pontuacao"] = df[["fora_da_cidade", "madrugada", "negada", "valor_alto"]].sum(axis=1)
suspeitas = df[df["pontuacao"] >= 2]
print(len(suspeitas))
print(suspeitas["cliente"].value_counts())

suspeitas = suspeitas.sort_values(["cliente", "data_transacao"])
suspeitas.to_excel("relatorio_suspeitas.xlsx", index=False)
print("Relatório gerado com", len(suspeitas), "transações suspeitas")