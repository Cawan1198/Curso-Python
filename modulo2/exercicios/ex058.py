from random import randint
pc = randint(0, 10)
print('Olá... Acabe de pendesar em um número entre 0 e 10.')
print('Quer tentar adivinhar?')
acertou = False
palpite = 0
while not acertou:
    jogador = int(input('Qual o seu palpite? '))
    palpite += 1
    if jogador == pc:
        acertou = True
    else:
        if jogador < pc:
            print('Mais... Tente novamente.')
        else:
            print('Menos... Tente novamente.')
print('Parábens, você acertou com {} tentativas.'.format(palpite))