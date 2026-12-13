from random import choice
print ('='*44)
print ('Vamos sortear um aluno para limpar o quadro!')
print ('='*44)
alu1 = str(input('Informe o nome do primeiro aluno: '))
alu2 = str(input('Informe o nome do segundo aluno: '))
alu3 = str(input('Informe o nome do terceiro aluno: '))
alu4 = str(input('Informe o nome do quarto aluno: '))
lista = [alu1, alu2, alu3, alu4]
escolhido = choice(lista)
print ('O aluno escolhido foi o(a): {}'.format(escolhido))