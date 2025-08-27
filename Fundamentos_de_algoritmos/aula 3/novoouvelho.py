from datetime import datetime
data = datetime.now()
ano_atual = data.year
ano_obtido = int(input("Ano que obteve o carro:"))
idade = ano_atual - ano_obtido

if idade<3:
    print("O carro é novo, pois tem menos de 3 anos")
else:
    print("O carro é velho, pois tem 3 anos ou mais")