from random import uniform
from math import trunc
num = uniform(0, 9999)
numint = trunc(num)
print ('Vamos sortear um número de 0 a 9999!')
print ('O número sorteado foi: {}'.format(numint))
uni = numint % 10
dezena = (numint // 10) % 10
centena = (numint // 100) % 10
milhar = (numint // 1000) % 10
print ('Unidade: {}'.format(uni))
print ('Dezena: {}'.format(dezena))
print ('Centena: {}'.format(centena))
print ('Milhar: {}'.format(milhar))
