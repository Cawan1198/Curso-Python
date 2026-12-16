print('NÚMERO PRIMO: SIM OU NÃO?')
n = int(input('Escolha um número: '))
s = 0
for c in range(1, n + 1):   
    if n % c == 0:
        s = s + 1
if s == 2:
    print('{} é um número primo.'.format(n))
else:
    print('{} não é um número primo.'.format(n))