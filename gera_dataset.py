import random
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd
import names

pasta_datasets = Path(__file__).parent / "datasets"

pasta_datasets.mkdir(parents=True, exist_ok=True)

LOJAS = [
    {"estado": "SP", "cidade": "São Paulo", 
    "vendedores": ["Ana Oliviera", "Lucas Pereira"]},
    {"estado": "MG", "cidade": "Belo Horizonte", 
    "vendedores": ["Carlos Silva", "Fernanda Costa"]},
    {"estado": "RJ", "cidade": "Rio de Janeiro", 
    "vendedores": ["Juliana Almeida", "Pedro Souza"]},
    {"estado": "RS", "cidade": "Porto ALegre", 
    "vendedores": ["Mariana Gomes", "Roberto Ferreira"]},
    {"estado": "SC", "cidade": "Florianópolis", 
    "vendedores": ["Gabriela Santos", "Tiago Lima"]}
]

PRODUTOS = [
    {"nome": "Smartphone Samsung Galaxy", "id": 0, "preço": 2500},
    {"nome": "Notebook Dell Inspiron", "id": 1, "preço": 4500},
    {"nome": "Tablet Apple Ipad", "id": 2, "preço": 3000},
    {"nome": "Smartwatch Garmin", "id": 3, "preço": 1200},
    {"nome": "Fone de ouvido Sony", "id": 4, "preço": 600},
]

FORMA_PAGAMENTO = ["cartão de crédito", "boleto", "pix", "dinheiro"]

GENERO_CLIENTES = ["masculino", "feminino"]

COMPRAS = []

for _ in range(2000):
    loja = random.choice(LOJAS)
    vendedor = random.choice(loja["vendedores"])
    produto = random.choice(PRODUTOS)
    hora_compra = datetime.now() - timedelta(
        days= random.randint(1, 365),
        hours= random.randint(-5, 5),
        minutes= random.randint(-30, 30)
    )
    genero_cliente = random.choice(GENERO_CLIENTES)
    nome_cliente = names.get_full_name(genero_cliente)
    forma_pagamento = random.choice(FORMA_PAGAMENTO)

    COMPRAS.append({
        "data": hora_compra,
        "id_compra": 0,
        "loja": loja["cidade"],
        "vendedor": vendedor,
        "produto": produto["nome"],
        "cliente": nome_cliente,
        "cliente_genero": genero_cliente,
        "forma_pagamento": forma_pagamento 
    })

df_compras = pd.DataFrame(COMPRAS).set_index("data").sort_index()
df_compras["id_compra"] = [i for i in range(len(df_compras))]

df_lojas = pd.DataFrame(LOJAS)

df_produtos = pd.DataFrame(PRODUTOS)

df_lojas.to_csv(pasta_datasets / "lojas.csv", decimal=",", sep=";")
df_produtos.to_csv(pasta_datasets / "produtos.csv", decimal=",", sep=";")
df_compras.to_csv(pasta_datasets / "compras.csv", decimal=",", sep=";")

df_lojas.to_excel(pasta_datasets / "lojas.xlsx")
df_produtos.to_excel(pasta_datasets / "produtos.xlsx")
df_compras.to_excel(pasta_datasets / "compras.xlsx")


