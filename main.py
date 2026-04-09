import matplotlib.pyplot as plt

turmas=["1ºA", "1ºB", "2ºA", "2ºB", "2ºC", "3ºA", "3ºB", "3ºC"]
medias_gerais=[7.4, 8.3, 7.2, 8.9, 7.8, 8.6, 9.2, 10.0]

plt.figure(figsize=(8,5))
plt.plot(turmas, medias_gerais)
plt.title('Médias de 2025', fontsize=14)
plt.xlabel('Turmas')
plt.ylabel('Médias')
plt.savefig('grafico_linha.png')

print('O gráfico de linha foi salvo!')

plt.figure(figsize=(8,5))
plt.bar(turmas, medias_gerais)
plt.title('Médias de 2025', fontsize=14)
plt.xlabel('Turmas')
plt.ylabel('Médias')
plt.savefig('grafico_barras_verticais.png')

print('O gráfico de barras verticais foi salvo!')

plt.figure(figsize=(8,5))
plt.barh(turmas, medias_gerais)
plt.title('Médias de 2025', fontsize=14)
plt.xlabel('Médias')
plt.ylabel('Turmas')
plt.savefig('grafico_barras_horizontais.png')

print('O gráfico de barras horizontais foi salvo!')

plt.figure(figsize=(8,8))
plt.pie(medias_gerais, labels=turmas, autopct='%1.1f%%')
plt.title('Médias de 2025', fontsize=14)
plt.savefig('grafico_pizza.png')

print('O gráfico de pizza foi salvo!')