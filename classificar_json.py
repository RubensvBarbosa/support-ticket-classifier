import anthropic
from modelos import Classificacao

client = anthropic.Anthropic()

# MUDANÇA 1: não precisa mais pedir JSON, só explicar os critérios
SYSTEM = """Você classifica pedidos de suporte de uma app.
Escala de urgencia:
- 1: não contem nada sobre app ou para suporte
- 2: problemas do dia dia que não são problemas tecnicos
- 3: problemas que faz o usuario ter uma experiencia na app ruim
- 4: problemas que faz que o utilizador não consiga entrar na aplicação ou problemas da aplicação
- 5: tudo que tiver impedindo o usuario a mexer na aplicação, acessar a aplicação ou problemas tecnicos
O resumo é uma frase curta, com no máximo 100 caracteres.
"""

textos = [
    "URGENTE: não consigo entrar na minha conta",
    "Minha fatura deste mês veio com valor errado",
    "O app travou e não abre desde ontem",
    "Vocês têm loja física no Porto?",
    "tô desesperada, a app não deixa eu logar",
]

for texto in textos:
    r = client.messages.parse(              # MUDANÇA 2: parse em vez de create
        model="claude-haiku-5-5",
        max_tokens=1000,
        system=SYSTEM,
        messages=[{"role": "user", "content": texto}],
        output_format=Classificacao,        # MUDANÇA 3: o formato obrigatório
    )
    c = r.parsed_output                     # MUDANÇA 4: já é um Classificacao
    print(f"[{c.urgencia}] {c.categoria}: {c.resumo}")