# # Exercicio 1

# class Retangulo:
#   def __init__(self, largura, comprimento):
#     self.largura = largura
#     self.comprimento = comprimento

#   def area(self):
#     return self.largura * self.comprimento
#   def perimetro(self):
#     return self.largura * 2 + self.comprimento * 2

# retangulo = Retangulo(5,3)
# print(retangulo.area())
# print(retangulo.perimetro())


# # Exercício 2

# class Pessoa:
#   def __init__(self, nome, idade):
#     self.nome = nome
#     self.idade = idade

#   def exibir_informacoes(self):
#     return f"{self.nome}, {self.idade}"

# pessoa = Pessoa("gustavo", 16)
# print(pessoa.exibir_informacoes())

# # Exercício 3

# class Produto:
#   def __init__(self, nome, preco, quantidade):
#     self.nome = nome
#     self.preco = preco
#     self.quantidade = quantidade
#   def valorTotal(self):
#     return self.preco * self.quantidade

# caneta = Produto("caneta", 1.50, 1000 )
# print(caneta.valorTotal())
  
  
# # Exercício 04
# class ContaBancaria:
#   def __init__(self, saldo):
#     self.saldo = saldo

#   def depositar(self, valor):
#     if valor < 0:
#       return "valor Inválido. Digite um número positivo!"
#     else:
#       self.saldo +=valor
#       return "Saldo atualizado com sucesso!"

#   def sacar(self, valor):
#     if valor > self.saldo:
#       return "Saldo insuficiente!"
#     elif self.saldo == 0:
#       return "Sem saldo na conta!"
#     else:
#       self.saldo -= valor
#       return "Saque efetuado com sucesso!"

# contaLudson = (ContaBancaria(100))
# print(contaLudson.depositar(50))
# print(contaLudson.sacar(200))


# # Exercício 5

# class Aluno:
#   def __init__(self, matricula, nome, p1, p2, trab1):
#     self.matricula = matricula
#     self.nome = nome
#     self.p1 = p1
#     self.p2 = p2
#     self.trab1 = trab1
#   def media(self):
#     return ((self.p1 * 2.5) + (self.p2 * 2.5) + (self.trab1 * 2.0)) / (2.5 + 2.5 + 2.0)
#   def notafinal(self):
#     if self.media() >= 7:
#       return 0
#     else:
#       return ((self.p1 * 2.5) + (self.p2 * 2.5) + (self.trab1 * 2.0)) / (2.5 + 2.5 + 2.0 + 3.0)

# prova = Aluno(76898, "gustavo", 8, 9, 9)
# print(prova.media())
# print(prova.notafinal())
      
  
#  # Exercício 6 

# class Pessoa:
#   def __init__(self, nome, idade, peso, altura):
#     self.nome = nome
#     self.idade = idade
#     self.peso = peso
#     self.altura = altura
#   def envelhecer(self, maisIdade):
#     self.idade += maisIdade
#     return "Envelhecido com sucesso!"
#     if self.idade < 21:
#       self.altura += maisIdade * 0.8
#   def engordar(self, maisPeso):
#     self.peso += maisPeso
#     return "Pesado com sucesso!"
#   def crescer(self, maisAltura):
#     self.altura += maisAltura
#     return "Cresceu com sucesso!"

# dados = Pessoa("joão", 14, 68, 1.73)
# print(dados.envelhecer(int(input("Digite uma idade para envelhecer: "))))
# print(dados.engordar(int(input("Digite um peso para engordar: "))))
# print(dados.crescer(int(input("Digite uma altura para crescer: "))))


    
  
    