pessoa = {
    "nome": "João",
    "idade": 30,
    "cidade": "Fortaleza",
    "estado": "Ceará", 
    "profissão": "Desenvolvedor"
}

def apresentar(a):
    print(f"Olá, meu nome é {a['nome']}, tenho {a['idade']} anos, moro em {a['cidade']} - {a['estado']} e trabalho como {a['profissão']}.")

apresentar(pessoa)