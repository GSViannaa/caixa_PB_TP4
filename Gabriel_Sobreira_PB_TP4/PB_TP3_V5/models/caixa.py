from models.cliente import Cliente
from tabulate import tabulate
from models.banco_clientes import BancoCliente

class Caixa:
    def __init__(self, produtos, banco_cliente: BancoCliente):
        self.produtos = produtos
        self.produtos_vendidos = []
        self.banco_cliente = banco_cliente  
        self.numero_cliente = 1

    def buscar_produto(self, id_produto):

        for p in self.produtos:
            if p.id == id_produto:
                return p
        return None
    
    def selecionar_cliente(self):
      
        try:
            id_cliente = int(input("Informe o ID do cliente: "))
        except ValueError:
            print("ID inválido. Será criado novo cliente.")
            id_cliente = None

        if id_cliente is not None:
            cliente_db = self.banco_cliente.buscar_por_id(id_cliente)
            if cliente_db:
                print(f"[OK] Cliente encontrado: {cliente_db.nome}")
                return cliente_db

        print("[INFO] Cliente não encontrado. Criando novo cadastro...")
        novo_cliente = self.banco_cliente.criar_cliente_generico()
        return novo_cliente

    def atender_cliente(self):
        cliente_db = self.selecionar_cliente()
        cliente = Cliente(
            numero=self.numero_cliente,
            id_cliente_db=cliente_db.id_cliente,
            nome_cliente_db=cliente_db.nome
        )

        while True:
            opcao = int(input("\n[1] Adicionar produto | [2] Finalizar compra: "))
            if opcao == 1:
                id_produto = int(input("ID do produto: "))
                produto = self.buscar_produto(id_produto)
                if produto:
                    qtd = int(input("Quantidade: "))
                    cliente.adicionar_produto(produto, qtd)
                else:
                    print("Produto não encontrado.")
            elif opcao == 2:
               
                cliente.imprimir_recibo()

             
                df_grouped = cliente.obter_itens_agrupados()
                for _, row in df_grouped.iterrows():
                    produto = self.buscar_produto(row["id_produto"])
                    if produto:
                        produto.reduzir_estoque(int(row["quantidade"]))

                self.produtos_vendidos.append(cliente)
                self.numero_cliente += 1
                break
            else:
                print("Opção inválida.")

    def fechar_caixa(self):

       print("\n=== FECHAMENTO DE CAIXA ===\n")

       if not self.produtos_vendidos:
            print("Nenhum cliente foi atendido.")
            return

       total_caixa = 0
       total_itens = 0
       tabela = []

       
       for cliente in self.produtos_vendidos:
            subtotal = cliente.calcular_total()
            total_caixa += subtotal
            qtd_itens_cliente = sum(item["quantidade"] for item in cliente.itens)
            total_itens += qtd_itens_cliente

            tabela.append([f"Cliente {cliente.numero}", qtd_itens_cliente, f"{subtotal:.2f}"])

     
       print(tabulate(tabela, headers=["Cliente", "Itens Vendidos", "Total ($)"], tablefmt="grid"))

        
       print("\n============================")
       print(f"Total de clientes: {len(self.produtos_vendidos)}")
       print(f"Total de itens vendidos: {total_itens}")
       print(f"Total arrecadado: {total_caixa:.2f}")
       print("============================")

 
       produtos_sem_estoque = [p for p in self.produtos if p.quantidade <= 0]

       if produtos_sem_estoque:
            print("\n========= Produtos sem estoque ==========")
            for p in produtos_sem_estoque:
                print(f"O produto {p.nome} ficou sem estoque")
            print("===========================================\n")
       else:
            print("\nNenhum produto ficou sem estoque.\n")

    