import pandas as pd

df_alunos = pd.read_csv("alunos.csv")

print (df_alunos)

# Preparando novos dados a serem inseridos
novo_aluno = {"Carimbo de data/hora" : "17/11/2025 13:27:42",
              "nome" : "Carlos",
              "cidade" : "Campo Grande",
              "zona" : "sul"
              }

# Concatenadndo os dados novos aos dados antigos
df_alunos = pd.concat([df_alunos, pd.DataFrame([novo_aluno])], ignore_index = True)

# Substituindo o alunos.csv para o novo alunos.csv
df_alunos.to_csv("alunos.csv", index=False)