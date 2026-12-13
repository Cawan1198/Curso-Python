from random import randint
from time import sleep
num = randint(0, 5)
num1 = int(input('Tente adivinhar qual número o PC escolheu de 0 a 5: '))
print('Processando...')
sleep(3)
if num1 == num:
    print('Você acertou!')
else:
    print('Você errou!')

