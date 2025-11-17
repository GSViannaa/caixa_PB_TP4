from models.banco_produtos import BancoProduto
from models.caixa import Caixa
from models.banco_clientes import BancoCliente

class SistemaCaixa:

    def __init__(self):
        self.service_produtos = BancoProduto()
        self.service_clientes = BancoCliente()

        self.produtos = self.service_produtos.listar_todos()
        self.caixa = Caixa(self.produtos, self.service_clientes)

    def executar(self):
        while True:
            print("\n==== MENU PRINCIPAL ====")
            print("[1] Novo atendimento")
            print("[2] Fechar caixa e sair")

            opcao = int(input("Escolha uma opção: "))

            if opcao == 1:
                self.caixa.atender_cliente()

            elif opcao == 2:
                self.caixa.fechar_caixa()
                self.service_produtos.salvar_todos(self.produtos)
                self.service_produtos.fechar()
                self.service_clientes.fechar()
                break

            else:
                print("Opção inválida.")
