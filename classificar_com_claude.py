import anthropic

client = anthropic.Anthropic()

# O contexto: as SUAS categorias, escritas no prompt
SYSTEM = (
    "Você classifica pedidos de suporte de uma app. "
    "Responda APENAS com uma palavra: faturamento, tecnico, conta ou outro."
)

textos = [
    "URGENTE: não consigo entrar na minha conta",
    "Minha fatura deste mês veio com valor errado",
    "O app travou e não abre desde ontem",
    "Vocês têm loja física no Porto?",
    "tô desesperada, a app não deixa eu logar",
]

custo_total = 0
for texto in textos:
    r = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,           # espaço para pensar E responder
        system=SYSTEM,
        messages=[{"role": "user", "content": texto}],
    )
    # pega só os blocos de texto, ignorando o raciocínio
    blocos_texto = [b.text for b in r.content if b.type == "text"]
    categoria = blocos_texto[0].strip() if blocos_texto else "(sem resposta)"

    custo = r.usage.input_tokens * 0.10 / 1_000_000 + r.usage.output_tokens * 0.50 / 1_000_000
    custo_total += custo
    tipos = [b.type for b in r.content]
    print(f"{categoria:<12} | {texto} | blocos: {tipos} | saída: {r.usage.output_tokens} tokens")