from domain.Brinquedo import brinquedo
from domain.Crianca import crianca
from domain.Emprestimo import emprestimo
from repositories.memory import db

class BrinquedotecaService:

    def criar_crianca(self, id: int, nome: str = "") -> crianca:
        if id in db.crianca_por_id:
            return db.crianca_por_id[id]
        Crianca = crianca(id=id, nome=nome)
        db.crianca_por_id[id] = Crianca
        return Crianca


    def 






service = BriquedotecaService()
