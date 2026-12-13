n1 = int(input('Primeiro número : '))
n2 = int(input('Segundo número: '))
n3 = int(input('Terceiro número: '))
menor = n1
maior = n2
if n2 < n1 and n2 < n3:
    menor = n2
if n3 < n1 and n3 < n2:
    menor = n3
if n1 > n2 and n1 > n3:
    maior = n2
if n3 > n1 and n3 > n2:
    maior = n3
print('{} é o maior número e {} é o menor.'.format(maior, menor))