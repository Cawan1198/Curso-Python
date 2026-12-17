from time import sleep
n1 = int(input('Informe o primeiro valor: '))
n2 = int(input('Informe o segundo valor: '))
opção = 0
while opção != 5:
    print('''[ 1 ] somar
[ 2 ] multiplicar
[ 3 ] maior
[ 4 ] novos números
[ 5 ] sair do programa''')
    opção = int(input('Qual a sua opção? '))
    if opção == 1:
        print('{} + {} = {}'.format(n1, n2, n1 + n2))
    elif opção == 2:
        print('{} x {} = {}'.format(n1, n2, n1 * n2))
    elif opção == 3:
        if n1 > n2:
            print('Entre {} e {} o maior é {}.'.format(n1, n2, n1))
        else:
            print('Entre {} e {} o maior é {}.'.format(n1, n2, n2))
    elif opção == 4:
        n1 = int(input('Informe o primeiro valor: '))
        n2 = int(input('Informe o segundo valor: '))
    elif opção == 5:      
        print('Finalizando...')
        sleep(1.5)
    else:
        print('Opção inválida, tente novamente.')
    print('=-=' * 10)
print('Você encerrou o programa.')