print ('O rendimento da nossa tinta é de 2,5L por m², vamos calcular quantos Litros você vai usar na sua parede.')
alt = float(input('Informe a altura da sua parede: '))
lar = float(input('Agora a largura da sua parede: '))
area = alt * lar
tinta = area / 2.5
print ('A sua parede tem {:.2f}m², e você vai precisar de {:.2f}L de tinta.'.format(area, tinta))