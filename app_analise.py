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

print(am.head(3))
print(ml.head(3))
print(sp.head(3))

df_total = pd.concat([am, ml, sp], ignore_index=True)

sem_nome = df_total["produto"] == "" #verificar produtos sem nome
preco_invalido = df_total["preco"] <= 0 #verificar precos invalidos

avaliacao_invalida = (
    (df_total["avaliacao"] < 0) |
    (df_total["avaliacao"] > 5)
) #verificar avaliacao fora do intervalo (de 0 a 5)

erros = (
    sem_nome | preco_invalido | avaliacao_invalida
)


rejeitados = df_total.loc[erros].copy()

validados = df_total.loc[~erros].copy()