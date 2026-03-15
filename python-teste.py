#declaração de classe
class Gafanhoto:
    def __init__(self): #método construtor
        self.nome = ""
        self.idade = 0
  
    #declaração instancia
    def aniversario(self):
        self.idade += 1
    
    def mensagem(self):
        return f"{self.nome} é Gafanhoto e tem {self.idade} anos de idade"
    
g1 = Gafanhoto()
g1.nome = "lucas"
g1.idade = 16
g1.aniversario()
print(g1.mensagem())

g2 = Gafanhoto()
g2.nome = "joão pedro"
g2.idade = 13
print("e", g2.mensagem())