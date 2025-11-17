import pandas as pd

df_modelo = pd.read_csv("modelos.csv", sep=";", encoding="utf-8")

print("Colunas encontradas no arquivo:")
print(list(df_modelo.columns))

id = 6

while (id<=8):
    if(id == 6):
        novo_modelo = {"id": id,
                       "modelo":"Airbus A321neo",
                       "companhia":"Azul",
                       "capacidade":"185",
                       "ano_fabricacao":"2021"}
    elif(id == 7):
        novo_modelo = {"id": id,
                       "modelo":"Boeing 747-8 Intercontinental",
                       "companhia":"Lufthansa",
                       "capacidade":"410",
                       "ano_fabricacao":"2016"}
    elif(id == 8):
        novo_modelo = {"id": id,
                       "modelo":"Embraer E195-E2",
                       "companhia":"KLM",
                       "capacidade":"132",
                       "ano_fabricacao":"2020"}
    df_modelo = pd.concat([df_modelo, pd.DataFrame([novo_modelo])], ignore_index = True)
    id+=1
    
print (df_modelo)

