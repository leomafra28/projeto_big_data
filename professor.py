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
print(df_vendas.columns)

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
teste = "Mary said: \"Paul\'s Letter\""
# 1. Produto Aparado
com_espaco = df_vendas[df_vendas['produto'].str.contains(
    r'^\s|\s$', na=False)]
df_vendas['produto'] = df_vendas['produto'].str.strip()
print("produto_aparado: ",len(com_espaco))
df_vendas.to_csv("resultado.csv")
# 2. Remover Símbolo da moeda: R$
moeda = df_vendas[df_vendas["preco"].str.contains(
    "R$", regex=False, na=False)]
df_vendas["preco"] = df_vendas["preco"].str.replace("R$", "", regex=False)
print("R$",len(moeda))
# Remover vírgula (decimal)
virgula = df_vendas[df_vendas["preco"].str.contains(
    ",", regex=False, na=False)]
df_vendas["preco"] = df_vendas["preco"].str.replace(",", ".", regex=False)
df_vendas["avaliacao"] = df_vendas["avaliacao"].str.replace(
    ",", ".", regex=False)
print("virgula",len(virgula))
# Remover ponto (inteiro)
ponto = df_vendas[df_vendas["quantidade"].str.contains(
    ".", regex=False, na=False)]
df_vendas["quantidade"] = df_vendas["quantidade"].str.replace(
    ".", "", regex=False)
print("ponto",len(ponto))

# Separar dataframes e preparar inserção
tem_dois_pontos = df_vendas[df_vendas['preco'].str.count(r'\.') == 2]
print("tem_dois_pontos", len(tem_dois_pontos.head()))
muitas = df_vendas[df_vendas["quantidade"].str.contains(
    "muitas", regex=False, na=False)]
rejeitados = pd.concat(
    [preco_negativo, avaliacao_invalida, indisponivel, muitas, vazio, tem_dois_pontos ], 
    axis=0)
existe = rejeitados.index.isin(df_vendas.index).all()
print("Existe", existe)
aceitos = df_vendas.drop(rejeitados.index)
print("rejeitados",len(rejeitados))
print("aceitos",len(aceitos))

SUPABASE_URL = "https://fdhbykbwfzhwfgrgrctb.supabase.co"
SUPABASE_KEY = "sb_publishable_M4p9PvzC12LB0aIddmAAZg_ygrRks2K"
# Inicializa a conexão
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
# evitar Erro ao salvar dados: Out of range float values are not JSON compliant: nan
aceitos = aceitos.fillna(0)
aceitos.to_csv("resultado.csv")
# Converter o DataFrame para o formato JSON/Dicionário que o Supabase exige
registros = aceitos.to_dict(orient='records')
# Inserir os dados na tabela 'produtos'
try:
    resposta = supabase.table('produtos').insert(registros).execute()
    print("Dados salvos com sucesso!")
    print(resposta.data)
except Exception as e:
    print(f"Erro ao salvar dados: {e}")

from supabase import create_client, Client