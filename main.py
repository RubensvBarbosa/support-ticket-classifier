from modelos import PedidoSuporte
from classificador_claude import classificar

pedidos = [
    PedidoSuporte(id=1, texto="URGENTE: não consigo entrar na minha conta", email_cliente="ana@email.com"),
    PedidoSuporte(id=2, texto="Minha fatura deste mês veio com valor errado", email_cliente="bruno@email.com"),
    PedidoSuporte(id=3, texto="O app travou e não abre desde ontem", email_cliente="carla@email.com"),
    PedidoSuporte(id=4, texto="Vocês têm loja física no Porto?", email_cliente="diego@email.com"),
    PedidoSuporte(id=5, texto="tô desesperada, a app não deixa eu logar", email_cliente="eva@email.com"),
]

resultados = [classificar(p) for p in pedidos]
resultados = sorted(resultados, key=lambda c: c.urgencia, reverse=True)

for c in resultados:
    print(f"[{c.urgencia}] {c.categoria}: {c.resumo}")