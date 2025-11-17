from datetime import datetime
from tabulate import tabulate
import pandas as pd


class Cliente: 

    def __init__(self, numero, id_cliente_db, nome_cliente_db ):
        self.numero = numero
        self.data = datetime.now()
        self.itens = []
        self.id_cliente_db = id_cliente_db
        self.nome_cliente_db = nome_cliente_db

    def adicionar_produto(self, produto, quantidade):
        total = produto.preco * quantidade
        self.itens.append({
            "id_produto": produto.id,
            "nome": produto.nome,
            "preco": produto.preco,
            "quantidade": quantidade,
            "total": total
        })

    def obter_itens_agrupados(self):
      
        df = pd.DataFrame(self.itens)
        df_grouped = df.groupby(
            ["id_produto", "nome", "preco"],
            as_index=False
        ).agg(
            quantidade=("quantidade", "sum"),
            total=("total", "sum")
        )
        return df_grouped


    def calcular_total(self):
        return sum(item["total"] for item in self.itens)

    def imprimir_recibo(self):
        
        print(f"\nCliente {self.numero} - {self.nome_cliente_db} (id={self.id_cliente_db})")
        print(f"Data: {self.data.strftime('%d/%m/%Y %H:%M')}\n")

        df_grouped = self.obter_itens_agrupados()
        tabela = []

        for i, row in df_grouped.iterrows():
            tabela.append([
                i + 1,
                row["nome"],
                int(row["quantidade"]),
                f"{row['preco']:.2f}",
                f"{row['total']:.2f}"
            ])

        headers = ["Item", "Produto", "Quant.", "Preço", "Total"]
        print(tabulate(tabela, headers=headers, tablefmt="grid",
                       stralign="left", numalign="right"))

        total_geral = df_grouped["total"].sum()
        print(f"\nTotal: {total_geral:.2f}")
        print(f"Atendimento ao cliente {self.numero} finalizado.\n")