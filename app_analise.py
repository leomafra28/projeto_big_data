import pandas as pd

am = pd.read_csv("amazon_produtos.csv") #tabela amazon
ml = pd.read_excel("mercado_livre_produtos.xlsx") #tabela mercado livre
sp = pd.read_json("shopee_produtos.json") # tabela shopee


#trocando os nomes das colunas
am = am.rename(columns={
    "product_name": "produto",
    "category": "categoria",
    "price": "preco",
    "rating": "avaliacao",
    "units_sold": "quantidade_vendas"
})

ml = ml.rename(columns={
    "Produto": "produto",
    "Categoria": "categoria",
    "Preço": "preco",
    "Avaliação": "avaliacao",
    "Vendas": "quantidade_vendas"
})

sp = sp.rename(columns={
    "item": "produto",
    "cat": "categoria",
    "valor": "preco",
    "nota": "avaliacao",
    "vendas": "quantidade_vendas"
})

df_total = pd.concat([am, ml, sp], ignore_index=True)

















#Filtração de dados

duplicados = df_total[df_total.duplicated()]
print("itens duplicados", len(duplicados))

preco_negativo = df_total[
    pd.to_numeric(df_total['preco'], errors='coerce') < 0]
print("itens com preço negativo: ", len(preco_negativo))

avaliacao_invalida = df_total[
    (pd.to_numeric(
        df_total['avaliacao'], errors='coerce') < 0) |
    (pd.to_numeric(
        df_total['avaliacao'], errors='coerce') > 5)
]
print("avaliacao_invalida",len(avaliacao_invalida))


indisponivel = df_total[df_total["preco"].astype(str).str.contains("indisponível", regex=False, na=False)]
print("indisponivel: ",len(indisponivel))


vazio = df_total[df_total["produto"] == '']
print("vazio", len(vazio))


df_invalidos = (duplicados | preco_negativo | avaliacao_invalida | indisponivel | vazio)

validos = df_total.loc[~df_invalidos].copy()
invalidos = df_total.loc[df_invalidos].copy()

validos.to_csv(
    "produtos_validos.csv",
    index=False,
    encoding="utf-8-sig"
)

invalidos.to_csv(
    "produtos_invalidos.csv",
    index=False,
    encoding="utf-8-sig"
)