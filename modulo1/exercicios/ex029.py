from random import randint
limite = 80
veloc = randint(0, 150)
veloc1 = veloc - limite
multa = veloc1 * 7
print('Velocidade = {}Km/h'.format(veloc))
if veloc >= limite:
    print('Você ultrapassou o limite em {}Km/h e recebeu uma multa de R${}'.format(veloc1, multa))
else:
    print('')