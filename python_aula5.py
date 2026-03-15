#declaração de classe
class Gafanhoto:
    def __init__(self, n = "", i = 0): #método construtor
        self.nome = n
        self.idade = i
  
    #declaração instancia
    def aniversario(self):
        self.idade += 1
    
    def mensagem(self):
        return f"{self.nome} é Gafanhoto e tem {self.idade} anos de idade"
   
nome = input("qual é o seu nome")
idade = int(input("qual é o sua idade")) 
g1 = Gafanhoto(nome, idade)
g1.aniversario()
print(g1.mensagem())

g2 = Gafanhoto("joão", 13)
print("e", g2.mensagem())