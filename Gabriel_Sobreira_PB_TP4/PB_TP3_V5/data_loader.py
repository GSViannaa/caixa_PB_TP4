import os
import pandas as pd
import requests
from bs4 import BeautifulSoup

from sqlalchemy.orm import Session
from sqlalchemy import func

from models.base import SessionLocal, data_dir
from models.clientes_db import ClienteDB
from models.produtos import Produto

URL_PRODUTOS = "https://pedrovncs.github.io/lindosprecos/produtos.html#"

CLIENTES_JSON = os.path.join(data_dir, "clientes.json")
PRODUTOS_CSV = os.path.join(data_dir, "produtos.csv")

def carregar_clientes_de_json():
 
    session: Session = SessionLocal()

    qtd = session.query(func.count(ClienteDB.id_cliente)).scalar()
    if qtd and qtd > 0:
        session.close()
        print("[INFO] Tabela cliente já possui registros. Pulando carga inicial.")
        return

    print("[INFO] Carregando clientes iniciais do JSON...")
    df = pd.read_json(CLIENTES_JSON)  
    registros = [ClienteDB(nome=linha["nome"]) for _, linha in df.iterrows()]
    session.add_all(registros)
    session.commit()
    session.close()
    print("[OK] Clientes iniciais carregados com sucesso.")
    
def atualizar_produtos_via_web():
    
    print("[INFO] Fazendo web scraping dos produtos...")
   
    tabelas = pd.read_html(URL_PRODUTOS)
    df = tabelas[0] 

   
    df.columns = ["nome", "quantidade", "preco"]


    df["quantidade"] = df["quantidade"].astype(int)
    df["preco"] = df["preco"].astype(float)

    df.to_csv(PRODUTOS_CSV, index=False)
    print(f"[OK] Arquivo CSV de produtos gerado em: {PRODUTOS_CSV}")

def importar_produtos_csv_para_banco():
   
    print("[INFO] Importando produtos do CSV para o banco...")
    df = pd.read_csv(PRODUTOS_CSV)

    session: Session = SessionLocal()
    
    session.query(Produto).delete()

    produtos = []
    for _, linha in df.iterrows():
        p = Produto(
            nome=linha["nome"],
            quantidade=int(linha["quantidade"]),
            preco=float(linha["preco"]),
        )
        produtos.append(p)

    session.add_all(produtos)
    session.commit()
    session.close()
    print(f"[OK] {len(produtos)} produtos importados para o banco.")

URL_PRODUTOS = "https://pedrovncs.github.io/lindosprecos/produtos.html"
PRODUTOS_CSV = os.path.join(data_dir, "produtos_web_scraping.csv")


def atualizar_produtos_via_web():
    response = requests.get(URL_PRODUTOS)
    if response.status_code != 200:
        print(f"[ERRO] Falha ao acessar a página. Status {response.status_code}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    cards = soup.find_all('div', class_='product-card')

    produtos = []

    for card in cards:
        nome_tag = card.find('h5', class_='card-title')
        preco_tag = card.find('p', class_='card-price')
        qtd_tag = card.find('p', attrs={'data-qtd': True})

        if nome_tag and preco_tag and qtd_tag:
            nome = nome_tag.get_text(strip=True)
            preco_str = preco_tag['data-preco'].replace("R$", "").replace(",", ".").strip()
            preco = float(preco_str)
            quantidade = int(qtd_tag['data-qtd'])

            produtos.append({
                'nome': nome,
                'preco': preco,
                'quantidade': quantidade
            })

    if not produtos:
        print("[AVISO] Nenhum produto foi extraído da página.")
        return

    df = pd.DataFrame(produtos)
    df.to_csv(PRODUTOS_CSV, index=False)
    print(f"[OK] {len(df)} produtos extraídos e salvos em '{PRODUTOS_CSV}'")