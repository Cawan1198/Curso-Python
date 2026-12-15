from time import sleep
from random import choice
jk = ['pedra', 'papel', 'tesoura']
print('''[ pedra ]
[ papel ]
[ tesoura ]''')
jogador = str(input('Faça a sua escolha: ')).strip().lower()
computador = choice(jk)
print('3')
sleep(0.5)
print('2')
sleep(0.5)
print('1...')
sleep(1)
print('Você {} X {} Computador'.format(jogador, computador))
if jogador == 'papel' and computador == 'pedra':
    print('\033[0;32mVOCÊ VENCEU!\033[m')
elif jogador == 'pedra' and computador == 'tesoura':
    print('\033[0;32mVOCÊ VENCEU!\033[m')
elif jogador == 'tesoura' and computador == 'papel':
    print('\033[0;32mVOCÊ VENCEU!\033[m')
elif computador == 'papel' and jogador == 'pedra':
    print('\033[0;31mVOCÊ PERDEU!\033[m')
elif computador == 'pedra' and jogador == 'tesoura':
    print('\033[0;31mVOCÊ PERDEU!\033[m')
elif computador == 'tesoura' and jogador == 'papel':
    print('\033[0;31mVOCÊ PERDEU!\033[m')
elif jogador == computador:
    print('\033[0;33mEMPATE\033[m')