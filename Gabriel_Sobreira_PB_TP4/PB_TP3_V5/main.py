from database.db_setup import criar_banco
from data_loader import (
    carregar_clientes_de_json,
    atualizar_produtos_via_web,
    importar_produtos_csv_para_banco
)
from models.sistema_caixa import SistemaCaixa

if __name__ == "__main__":
    criar_banco()                     
    carregar_clientes_de_json()       
    atualizar_produtos_via_web()      
    importar_produtos_csv_para_banco()

    sistema = SistemaCaixa()
    sistema.executar()