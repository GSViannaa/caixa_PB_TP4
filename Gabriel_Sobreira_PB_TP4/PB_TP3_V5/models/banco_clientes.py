# models/banco_clientes.py
from sqlalchemy.orm import Session
from models.base import SessionLocal
from models.clientes_db import ClienteDB

class BancoCliente:
    def __init__(self):
        self.session: Session = SessionLocal()

    def buscar_por_id(self, id_cliente: int):
        return self.session.get(ClienteDB, id_cliente)

    def criar_cliente_generico(self) -> ClienteDB:
       
        cliente = ClienteDB(nome="TEMP")
        self.session.add(cliente)
        self.session.commit()
        self.session.refresh(cliente) 

        cliente.nome = f"Cliente {cliente.id_cliente}"
        self.session.commit()
        self.session.refresh(cliente)
        print(f"[OK] Cliente cadastrado: {cliente.nome} (id={cliente.id_cliente})")
        return cliente

    def fechar(self):
        self.session.close()
