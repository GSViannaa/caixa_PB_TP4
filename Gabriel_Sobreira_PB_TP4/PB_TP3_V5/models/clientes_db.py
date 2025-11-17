from sqlalchemy import Column, Integer, String
from models.base import Base

class ClienteDB(Base):
    __tablename__ = "cliente"

    id_cliente = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)

    def __repr__(self):
        return f"{self.id_cliente} - {self.nome}"
