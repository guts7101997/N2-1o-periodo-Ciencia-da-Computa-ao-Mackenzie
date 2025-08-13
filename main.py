import random

# criando as funcionalidades do menu


def cadastro_exercício():
    nome = input("Digite o nome do exercício a ser cadastrado: ")
    tempo = int(input("Quanto tempo foi gasto, em minutos, no exercício? "))
    calorias = int(input("Quantas calorias foram gastas no exercício? "))
    dia = input("Em qual dia da semana o exercício foi realizado? ").lower()
    cadastro = [nome, tempo, calorias, dia]
    print("Exercício cadastrado com sucesso!")

    return cadastro


def relatorio_diario(dias_semana):
    dia = input("Deseja ver o relatório de qual dia da semana? ").lower()
    calorias = 0
    tempo = 0

    # verificando qual dia é referido
    if dia == "segunda":
        dia_escolhido = dias_semana[0]
    elif dia == "terça" or dia == "terca":
        dia_escolhido = dias_semana[1]
    elif dia == "quarta":
        dia_escolhido = dias_semana[2]
    elif dia == "quinta":
        dia_escolhido = dias_semana[3]
    elif dia == "sexta":
        dia_escolhido = dias_semana[4]
    elif dia == "sábado" or dia == "sabado":
        dia_escolhido = dias_semana[5]
    elif dia == "domingo":
        dia_escolhido = dias_semana[6]
    else:
        print("Dia inválido")

    exercicios_mostrados = []
    print("Exercícios realizados: ")
    # verificando se tem exercicios cadastrados no dia escolhido
    if len(dia_escolhido) == 0:
        print("Não há exercícios cadastrados neste dia.")
    else:
        for exercicios in dia_escolhido:
            if exercicios not in exercicios_mostrados:
                exercicios_mostrados.append(exercicios)
                print(exercicios[0])
            tempo += exercicios[1]
            calorias += exercicios[2]

    print(f"Total de calorias: {calorias}")
    print(f"Tempo gasto no dia: {tempo} minutos")


def calcular_imc():
    peso = float(input("Qual seu peso atual em quilos(kg)? "))
    altura = float(input("Qual sua altura em metros(m)? "))
    imc = peso / (altura**2)
    print("Situação do IMC: ")
    if imc < 18.5:
        print("Magreza")
    elif imc >= 18.5 and imc <= 24.9:
        print("Saudável")
    elif imc >= 25 and imc <= 29.9:
        print("Sobrepeso")
    elif imc >= 30 and imc <= 34.9:
        print("Obesidade grau I")
    elif imc >= 35 and imc <= 39.9:
        print("Obesidade grau II (severa)")
    else:
        print("Obesidade grau III (mórbida)")


def meta_semanal(exercicios):
    meta = int(
        input("Qual a meta semanal de calorias quimadas que você deseja atingir? "))
    gasto_feito = 0
    for exercicio in exercicios:
        gasto_feito += exercicio[2]

    if gasto_feito == meta:
        print("A meta foi alcançada")
    elif gasto_feito > meta:
        print(f"A meta foi superada em {gasto_feito - meta} calorias")
    else:
        print(f"Faltam {meta - gasto_feito} calorias para alcançar a meta")


def frases_motivacionais():
    frases = ["Você não precisa ser o melhor, só precisa ser melhor do que ontem.",
              "Disciplina é fazer o que precisa ser feito, mesmo quando você não quer.",
              "Corpo saudável, mente imbatível.",
              "O suor de hoje é o resultado de amanhã.",
              "Não é sobre ter tempo, é sobre fazer tempo.",
              "Desista das desculpas, não dos seus objetivos.",
              "O progresso acontece fora da zona de conforto.",
              "Transformação começa com atitude.",
              "Cada repetição te deixa mais perto da sua melhor versão.",
              "Você é mais forte do que pensa. Prove isso a si mesmo."]
    frase_escolhida = random.choice(frases)
    print(frase_escolhida)


def media_calorias(exercicios, exercicio):
    sum_calorias = 0
    cont = 0
    for i in exercicios:
        if i[0] == exercicio:
            sum_calorias += i[2]
            cont += 1
    media = sum_calorias / cont
    return media


def tabela_calorias(exercicios):
    resumo = {}

    for exercicio in exercicios:
        nome = exercicio[0].lower()
        calorias = exercicio[2]
        if nome in resumo:
            resumo[nome] += calorias
        else:
            resumo[nome] = calorias

    for nome, total_calorias in resumo.items():
        print(f"{nome} =", end=" ")
        quant_barras = int(total_calorias / 10)
        print("#" * quant_barras)


def menu():
    # incilaizando listas
    resp = 0
    exercicios = []

    segunda = []
    terca = []
    quarta = []
    quinta = []
    sexta = []
    sabado = []
    domingo = []

    while resp != 8:
        print("1. Cadastrar exercício á rotina?")
        print("2. Relatório diário?")
        print("3. Calcular IMC?")
        print("4. Checar meta semanal de calorias?")
        print("5. Receber alguma frase motivacional?")
        print("6. Média de calorias gastas por exercício?")
        print("7. Tabela da quantidade de calorias gastas por exercício?")
        print("8. Fechar menu.")
        resp = int(input("Resposta: "))

        dias_semana = [segunda, terca, quarta, quinta, sexta, sabado, domingo]

        if resp == 1:
            exercicio = cadastro_exercício()
            print()
            exercicios.append(exercicio)
            # atribuindo os exercicios ao seu dia

            if exercicio[3] == "segunda":
                segunda.append(exercicio)
            elif exercicio[3] == "terça" or exercicio[3] == "terca":
                terca.append(exercicio)
            elif exercicio[3] == "quarta":
                quarta.append(exercicio)
            elif exercicio[3] == "quinta":
                quinta.append(exercicio)
            elif exercicio[3] == "sexta":
                sexta.append(exercicio)
            elif exercicio[3] == "sabado":
                sabado.append(exercicio)
            elif exercicio[3] == "domingo":
                domingo.append(exercicio)

        elif resp == 2:
            if len(exercicios) == 0:
                print("Não há exercícios cadastrados.")
            else:
                relatorio_diario(dias_semana)
                print()
        elif resp == 3:
            calcular_imc()
            print()
        elif resp == 4:
            meta_semanal(exercicios)
            print()
        elif resp == 5:
            frases_motivacionais()
            print()
        elif resp == 6:
            exercicio = input(
                "Deseja verificar a média de calorias gasta por qual exercício: ").lower()
            media = media_calorias(exercicios, exercicio)
            print(f"A média de calorias gastas é de {media:.2f} calorias.")
            print()
        elif resp == 7:
            tabela_calorias(exercicios)
            print()
        elif resp == 8:
            print("Obrigado por usar o nosso serviço!")
        else:
            print("Resposta inválida")


# executando o menu
menu()
