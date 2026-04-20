from typing import Dict
from domain.Brinquedo import brinquedo
from domain.Crianca import crianca
from domain.Emprestimo import emprestimo

class MemoryDB:
    def __init__(self):
        self.brinquedo_por_id: Dict[int, brinquedo] = {}
        self.crianca_por_id: Dict[int, crianca] = {}
        self.emprestimo_por_id: Dict[int, emprestimo] = {}

db = MemoryDB()