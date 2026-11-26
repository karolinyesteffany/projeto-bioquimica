from flask import Flask, render_template, request, session
import random

app = Flask(__name__)

# Chave utilizada para armazenar o progresso dos exercícios
app.secret_key = "chave-projeto-bioquimica"


# =====================================================
# QUESTÕES DO EXERCÍCIO DE ÁGUA E SOLUÇÕES
# =====================================================

questoes_agua = [
    {
        "tema": "1.1 Funções da Água",
        "pergunta": "O citoplasma celular é composto por organelas dispersas numa solução aquosa denominada citosol. A água, portanto, tem um papel fundamental na célula. Das funções que a água desempenha no citosol, qual NÃO está correta?",
        "alternativas": [
            "Participa do equilíbrio osmótico.",
            "Catalisa reações químicas.",
            "Atua como solvente universal.",
            "Participa de reações de hidrólise.",
            "Participa no transporte de moléculas."
        ],
        "correta": 1,
        "explicacao": "A água não catalisa reações químicas — essa é uma função das enzimas. No citosol, a água atua como solvente, transporta moléculas, participa da hidrólise e mantém o equilíbrio osmótico."
    },
    {
        "tema": "1.1 Teor de Água",
        "pergunta": "Pode-se dizer corretamente que o teor de água nos tecidos animais superiores:",
        "alternativas": [
            "É maior quanto maior seu metabolismo e diminui com o aumento da idade.",
            "É maior quanto maior o seu metabolismo e aumenta com o aumento da idade.",
            "É maior quanto menor o seu metabolismo e diminui com o aumento da idade.",
            "É maior quanto menor seu metabolismo e aumenta com o aumento da idade.",
            "Apresenta variações diferentes das citadas nas alternativas anteriores."
        ],
        "correta": 0,
        "manter_ultima": True,
        "explicacao": "Tecidos com maior atividade metabólica necessitam de maior concentração de água para as reações celulares, e a proporção de água corporal diminui com o avanço da idade."
    },
    {
        "tema": "1.1 Reações Metabólicas",
        "pergunta": "A água é peça-chave em reações do organismo. Quais são os exemplos de reações em que a água é incorporada (consumida) e liberada (produzida), respectivamente, durante o metabolismo dos organismos?",
        "alternativas": [
            "Fotossíntese e respiração aeróbica.",
            "Respiração aeróbica e fotossíntese.",
            "Osmose e difusão simples.",
            "Fermentação e fotossíntese."
        ],
        "correta": 0,
        "explicacao": "Na fotossíntese, a água é incorporada como reagente. Na respiração aeróbica, a água é liberada como produto."
    },
    {
        "tema": "1.1 Água no Corpo Humano",
        "pergunta": "Qual é a porcentagem aproximada (em massa) de água no corpo humano e como essa quantidade varia conforme a idade?",
        "alternativas": [
            "Cerca de 65% a 70%; pessoas mais jovens têm proporcionalmente mais água do que pessoas mais velhas.",
            "Cerca de 65% a 70%; a porcentagem permanece exatamente igual em todas as idades.",
            "Cerca de 30% a 40%; pessoas mais velhas apresentam maior concentração de água nos tecidos.",
            "Cerca de 90%; o teor de água aumenta progressivamente do nascimento até a velhice."
        ],
        "correta": 0,
        "explicacao": "Aproximadamente 65% a 70% da massa corporal humana é composta por água. Pessoas mais jovens têm proporcionalmente mais água do que pessoas mais velhas."
    },
    {
        "tema": "1.1 Propriedades Físicas",
        "pergunta": "A água é a substância mais abundante em um ser vivo, constituindo cerca de 75% a 85% de sua massa corporal. Duas propriedades destacam-se como extremamente importantes para a vida e derivam das ligações de hidrogênio e da polaridade da molécula de água, respectivamente. São elas:",
        "alternativas": [
            "Coesão e adesão.",
            "Coesão e capilaridade.",
            "Tensão superficial e adesão.",
            "Tensão superficial e capilaridade.",
            "Adesão e neutralidade."
        ],
        "correta": 0,
        "explicacao": "As ligações de hidrogênio entre moléculas vizinhas garantem a coesão da água, enquanto a polaridade permite a adesão da água a outras substâncias e superfícies polares."
    },
    {
        "tema": "1.1 Propriedades Físico-Químicas",
        "pergunta": "A maior parte dos seres vivos é constituída por água, responsável por 70% a 85% de sua massa. Considere as afirmativas abaixo relacionadas às propriedades físico-químicas da água:\n\nI) A molécula de água é polarizada, ou seja, apesar de ter carga elétrica total igual a zero, possui carga elétrica parcial negativa na região do oxigênio e carga elétrica parcial positiva na região de cada hidrogênio.\n\nII) Na água em estado líquido, a atração entre moléculas vizinhas cria uma espécie de rede fluida, em contínuo rearranjo, com pontes de hidrogênio se formando e se rompendo a todo momento.\n\nIII) A tensão superficial está presente nas gotas de água, sendo responsável pela forma peculiar que elas possuem.\n\nIV) O calor específico é definido como a quantidade de calor absorvida durante a vaporização de uma substância em seu ponto de ebulição.\n\nAssinale a alternativa que contém todas as afirmativas CORRETAS:",
        "alternativas": [
            "I e III.",
            "II e IV.",
            "I, II e III.",
            "I, II e IV.",
            "I, III e IV."
        ],
        "correta": 2,
        "explicacao": "As afirmativas I, II e III estão corretas. A IV está incorreta porque descreve o calor de vaporização, e não o calor específico."
    },
    {
        "tema": "1.1 Propriedades Biológicas",
        "pergunta": "A água apresenta inúmeras propriedades que são fundamentais para os seres vivos. Qual, dentre as características a seguir relacionadas, é uma propriedade da água de importância fundamental para os sistemas biológicos?",
        "alternativas": [
            "Possui baixo calor específico, pois sua temperatura varia com muita facilidade.",
            "Suas moléculas são formadas por hidrogênios de disposição espacial linear.",
            "Seu ponto de ebulição é entre 0 e 100 °C.",
            "É um solvente limitado, pois não é capaz de se misturar com muitas substâncias.",
            "Possui alta capacidade térmica e é solvente de muitas substâncias."
        ],
        "correta": 4,
        "explicacao": "A água possui alta capacidade térmica, ajudando na estabilidade térmica dos organismos, e dissolve grande variedade de biomoléculas polares e iônicas."
    },
    {
        "tema": "1.1 Termorregulação",
        "pergunta": "Durante uma competição esportiva, observa-se uma intensa sudorese nos atletas, que tem como principal função:",
        "alternativas": [
            "Aliviar a excreção renal.",
            "Controlar a pressão arterial.",
            "Eliminar os resíduos metabólicos.",
            "Manter a temperatura corporal.",
            "Todas as alternativas."
        ],
        "correta": 3,
        "manter_ultima": True,
        "explicacao": "Devido ao alto calor de vaporização da água, a evaporação do suor retira calor da superfície da pele, atuando como principal mecanismo de manutenção da temperatura corporal."
    }
]


# =====================================================
# FUNÇÃO PARA INICIAR OU REINICIAR O QUIZ DE ÁGUA
# =====================================================

def iniciar_quiz_agua():

    ordem = list(range(len(questoes_agua)))
    random.shuffle(ordem)

    session["ordem_agua"] = ordem

    session["questao_atual_agua"] = 0
    session["pontuacao_agua"] = 0
    session["erros_agua"] = []
    session["respondida_agua"] = False

    session.pop("resposta_selecionada_agua", None)
    session.pop("correta_agua", None)
    session.pop("explicacao_agua", None)
    session.pop("indice_correto_agua", None)

    opcoes = {}

    for indice in range(len(questoes_agua)):

        alternativas = list(
            range(len(questoes_agua[indice]["alternativas"]))
        )

        if questoes_agua[indice].get("manter_ultima"):

            anteriores = alternativas[:-1]
            random.shuffle(anteriores)

            alternativas = anteriores + [alternativas[-1]]

        else:

            random.shuffle(alternativas)

        opcoes[str(indice)] = alternativas

    session["opcoes_agua"] = opcoes


# =====================================================
# FUNÇÃO PARA MONTAR A QUESTÃO ATUAL
# =====================================================

def montar_questao_agua():

    ordem = session["ordem_agua"]
    posicao = session["questao_atual_agua"]

    indice = ordem[posicao]
    questao = questoes_agua[indice]

    alternativas = []

    for numero in session["opcoes_agua"][str(indice)]:

        alternativas.append({
            "indice": numero,
            "texto": questao["alternativas"][numero]
        })

    return questao, alternativas, indice


# =====================================================
# FUNÇÃO PARA MOSTRAR O RESULTADO FINAL
# =====================================================

def mostrar_resultado_agua():

    return render_template(
        "exercicios-agua.html",
        fim=True,
        pontuacao=session["pontuacao_agua"],
        total=len(questoes_agua),
        erros=session["erros_agua"]
    )


# =====================================================
# PÁGINA INICIAL
# =====================================================

@app.route("/")
def inicio():
    return render_template("index.html")


# =====================================================
# PÁGINA DE MATÉRIAS
# =====================================================

@app.route("/materias")
def materias():
    return render_template("materias.html")


# =====================================================
# MATÉRIA: ÁGUA E SOLUÇÕES
# =====================================================

@app.route("/materias/agua")
def agua():
    return render_template("agua.html")


@app.route("/materias/agua/jogo")
def jogo_agua():
    return render_template("jogo-agua.html")


@app.route("/materias/agua/exercicios", methods=["GET", "POST"])
def exercicios_agua():

    if request.method == "GET":
        iniciar_quiz_agua()

    if request.method == "POST":

        acao = request.form.get("acao")

        if acao == "reiniciar":

            iniciar_quiz_agua()

        elif acao == "responder" and not session.get("respondida_agua"):

            questao, alternativas, indice = montar_questao_agua()

            resposta = request.form.get("resposta")

            if resposta is not None:

                try:
                    resposta = int(resposta)
                except ValueError:
                    resposta = None

                indices_validos = [
                    alternativa["indice"]
                    for alternativa in alternativas
                ]

                if resposta in indices_validos:

                    correta = questao["correta"]
                    acertou = resposta == correta

                    session["resposta_selecionada_agua"] = resposta
                    session["correta_agua"] = acertou
                    session["explicacao_agua"] = questao["explicacao"]
                    session["indice_correto_agua"] = correta

                    if acertou:

                        session["pontuacao_agua"] += 1

                    else:

                        erros = session["erros_agua"]

                        erros.append({
                            "pergunta": questao["pergunta"],
                            "resposta": questao["alternativas"][resposta],
                            "resposta_correta": questao["alternativas"][correta],
                            "explicacao": questao["explicacao"]
                        })

                        session["erros_agua"] = erros

                    session["respondida_agua"] = True

        elif acao == "proxima" and session.get("respondida_agua"):

            session["questao_atual_agua"] += 1
            session["respondida_agua"] = False

            session.pop("resposta_selecionada_agua", None)
            session.pop("correta_agua", None)
            session.pop("explicacao_agua", None)
            session.pop("indice_correto_agua", None)

    if session["questao_atual_agua"] >= len(questoes_agua):
        return mostrar_resultado_agua()

    questao, alternativas, indice = montar_questao_agua()

    progresso = (
        (session["questao_atual_agua"] + 1)
        / len(questoes_agua)
    ) * 100

    return render_template(
        "exercicios-agua.html",
        fim=False,
        questao=questao,
        alternativas=alternativas,
        numero=session["questao_atual_agua"] + 1,
        total=len(questoes_agua),
        pontuacao=session["pontuacao_agua"],
        respondida=session.get("respondida_agua", False),
        resposta_selecionada=session.get("resposta_selecionada_agua"),
        indice_correto=session.get("indice_correto_agua"),
        correta=session.get("correta_agua"),
        explicacao=session.get("explicacao_agua"),
        progresso=progresso
    )


# =====================================================
# MATÉRIA: MÉTODOS DE ESTUDOS EM BIOQUÍMICA
# =====================================================

@app.route("/materias/metodos")
def metodos():
    return render_template("metodos.html")


@app.route("/materias/metodos/jogo")
def jogo_metodos():
    return render_template("jogo-metodos.html")


@app.route("/materias/metodos/exercicios")
def exercicios_metodos():
    return render_template("exercicios-metodos.html")


# =====================================================
# MATÉRIA: PROTEÍNAS
# =====================================================

@app.route("/materias/proteinas")
def proteinas():
    return render_template("proteinas.html")


@app.route("/materias/proteinas/jogo")
def jogo_proteinas():
    return render_template("jogo-proteinas.html")


@app.route("/materias/proteinas/exercicios")
def exercicios_proteinas():
    return render_template("exercicios-proteinas.html")


# =====================================================
# MATÉRIA: ENZIMAS
# =====================================================

@app.route("/materias/enzimas")
def enzimas():
    return render_template("enzimas.html")


# =====================================================
# MATÉRIA: CARBOIDRATOS
# =====================================================

@app.route("/materias/carboidratos")
def carboidratos():
    return render_template("carboidratos.html")


# =====================================================
# MATÉRIA: ÁCIDOS NUCLEICOS
# =====================================================

@app.route("/materias/acidos-nucleicos")
def acidos_nucleicos():
    return render_template("acidos-nucleicos.html")


# =====================================================
# MATÉRIA: LIPÍDEOS
# =====================================================

@app.route("/materias/lipideos")
def lipideos():
    return render_template("lipideos.html")


# =====================================================
# INICIAR SERVIDOR
# =====================================================

if __name__ == "__main__":
    app.run(debug=True)