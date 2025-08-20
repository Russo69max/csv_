import csv

dc = open ("dados.csv")
arquivo = csv.DictReader(dc)

for linha in arquivo:
    if linha ['Modelo']:
        print(linha)
        