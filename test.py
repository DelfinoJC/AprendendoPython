dados = [
    {"nota": "Alice", "horas": 30},
    {"nota": "Bob", "horas": 25}, 
    {"nota": "Charlie", "horas": 35}
]

totalHoras = 0 

for aluno in dados:
    totalHoras += aluno["horas"]
print(f"Total de horas: {totalHoras}")