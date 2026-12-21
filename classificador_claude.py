import anthropic
from modelos import PedidoSuporte, Classificacao

client = anthropic.Anthropic()

SYSTEM = """Você classifica pedidos de suporte de uma app.
Escala de urgencia:
- 1: só uma pergunta ou assunto sem relação com a app, não há problema para resolver
- 2: incômodo pequeno, a pessoa usa tudo normalmente (ex.: erro visual, sugestão)
- 3: a pessoa usa a app, mas tem um problema que precisa de correção (ex.: cobrança errada, lentidão)
- 4: consegue entrar, mas uma função importante não funciona
- 5: não consegue entrar ou usar a app de jeito nenhum
O resumo é uma frase curta, com no máximo 100 caracteres.
"""


def classificar(pedido: PedidoSuporte) -> Classificacao:
    r = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=1000,
        system=SYSTEM,
        messages=[{"role": "user", "content": pedido.texto}],
        output_format=Classificacao,
    )
    return r.parsed_output