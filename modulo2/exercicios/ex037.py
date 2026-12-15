from time import sleep
num = int(input('Escolha um número inteiro: '))
print('''Vamos converter o número escolhido.
[ 1 ] - binário
[ 2 ] - octal
[ 3 ] - hexadecimal
[ 0 ] - cancelar''')
escolha = str(input('Escolha uma das 4 opções acima: '))
if escolha == '1':
    print('\033[0;32mPENSANDO...\033[m')
    sleep(3)
    print('{:.0f} convertido para binário: {}'.format(num, bin(num)[2:]))
elif escolha == '2':
    print('\033[0;32mPENSANDO...\033[m')
    sleep(3)
    print('{:.0f} convertido para octal: {}'.format(num, oct(num)[2:]))
elif escolha == '3':
    print('\033[0;32mPENSANDO...\033[m')
    sleep(3)
    print('{:.0f} convertido para hexadecimal: {}'.format(num, hex(num)[2:]))
else:
    print('\033[0;31mCANCELANDO...\033[m')
    sleep(3)
    print('Operação cancelada!')
