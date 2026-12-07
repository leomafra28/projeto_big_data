# Dataframe: Tipo de dado de linhas e colunas
# Pandas: Biblioteca para trabalhar com Dataframes
import pandas as pd
# Importar datasets
df_amz = pd.read_csv("amazon_produtos.csv")
df_shp = pd.read_json("shopee_produtos.json")
df_ml = pd.read_excel("mercado_livre_produtos.xlsx")
# Formatar as colunas
df_amz = df_amz.rename(columns={
    'product_name': 'produto',
    'category': 'categoria',
    'price': 'preco',
    'rating': 'avaliacao',
    'units_sold': 'quantidade',
})
df_shp = df_shp.rename(columns={
    'item': 'produto',
    'cat': 'categoria',
    'valor': 'preco',
    'nota': 'avaliacao',
    'vendas': 'quantidade',
})
df_ml = df_ml.rename(columns={
    'Produto': 'produto',
    'Categoria': 'categoria',
    'Preço': 'preco',
    'Avaliação': 'avaliacao',
    'Vendas': 'quantidade',
})
# juntar os três datasets
df_vendas = pd.concat(
    [df_amz,df_shp,df_ml],axis=0,ignore_index=True)

# Tratar inconsistências irreparáveis
# No final ter quatro variáveis contendo:
#   remover itens duplicados
duplicados = df_vendas[df_vendas.duplicated()]
print("itens duplicados", len(duplicados))
#   itens com preço negativo
preco_negativo = df_vendas[
    pd.to_numeric(df_vendas['preco'], errors='coerce') < 0]
print("itens com preço negativo: ", len(preco_negativo))
#   itens com nota acima de 5
avaliacao_invalida = df_vendas[
    (pd.to_numeric(
        df_vendas['avaliacao'], errors='coerce') < 0) |
    (pd.to_numeric(
        df_vendas['avaliacao'], errors='coerce') > 5)
]
print("avaliacao_invalida",len(avaliacao_invalida))
#   itens com preço escrito "indisponível"
indisponivel = df_vendas[df_vendas["preco"].str.contains("indisponível", regex=False, na=False)]
print("indisponivel: ",len(indisponivel))
#   itens com produto vazio
vazio = df_vendas[df_vendas["produto"] == '']
print("vazio", len(vazio))

# Inconsistências: Recuperáveis
# 1. Produto Aparado: tirar espaços do início e fim
# 2. Remover Símbolo da moeda: R$
# 3. Remover vírgula (decimal: preco e avaliacao)
# 4. Remover ponto (inteiro: quantidade)