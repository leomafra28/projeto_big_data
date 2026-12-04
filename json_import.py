# Importa a biblioteca Pandas
import pandas as pd

# Lê o arquivo JSON e transforma em DataFrame
df = pd.read_json("produtos.json")
am = pd.read_csv("amazon_produtos.csv") #tabela amazon
ml = pd.read_excel("mercado_livre_produtos.xlsx") #tabela mercado livre
sp = pd.read_json("shopee_produtos.json") # tabela shopee


# Exibe os primeiros registros
print(df.head(15))

# Exibe informações sobre o DataFrame
print(df.info())

# Exibe a quantidade de linhas e colunas
print(df.shape)

# Exibe os nomes das colunas
print(df.columns)

# Exibe estatísticas das colunas numéricas
print(df.describe())

# Renomeia as colunas do DataFrame
df = df.rename(columns={
    "item": "produto",
    "cat": "categoria",
    "valor": "preco",
    "nota": "avaliacao",
    "vendas": "quantidade_vendas"
})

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

# Exibe os novos nomes
print(df.columns, am.columns, ml.columns, sp.columns)

# Exibe o DataFrame atualizado
print(df.head())

# Verifica produtos sem nome
sem_nome = df["produto"] == ""
none_am = am["produto"] == ""
none_sp = sp["produto"] == ""
none_ml = ml["produto"] == ""

# Verifica preços inválidos
preco_invalido = df["preco"] <= 0

# Verifica avaliações fora do intervalo permitido
avaliacao_invalida = (
    (df["avaliacao"] < 0) |
    (df["avaliacao"] > 5)
)

# Exibe a quantidade de registros encontrados em cada condição
print("Produtos sem nome:", sem_nome.sum())
print("Preços inválidos:", preco_invalido.sum())
print("Avaliações inválidas:", avaliacao_invalida.sum())

# Combina todas as condições de erro
erros = (
    sem_nome |
    preco_invalido |
    avaliacao_invalida
)

# Registros que apresentam pelo menos um problema
rejeitados = df.loc[erros].copy()

# Registros que não apresentam nenhum problema
validos = df.loc[~erros].copy()

# Exibe os resultados
print("Registros originais:", len(df))
print("Registros válidos:", len(validos))
print("Registros rejeitados:", len(rejeitados))

print("\nProdutos válidos:")
print(validos)

print("\nProdutos rejeitados:")
print(rejeitados)

# Salva os registros válidos em um CSV
validos.to_csv(
    "produtos_validos.csv",
    index=False,
    encoding="utf-8-sig"
)

# Salva os registros rejeitados em outro CSV
rejeitados.to_csv(
    "produtos_rejeitados.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Arquivos gerados com sucesso!")