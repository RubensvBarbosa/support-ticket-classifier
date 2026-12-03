from modelos import PedidoSuporte, Classificacao

PALAVRAS = {
    "faturamento": ["fatura", "cobrança", "pagamento", "reembolso"],
    "tecnico": ["erro", "não abre", "bug", "travou"],
    "conta": ["senha", "login", "entrar", "cadastro"],
}


def classificar(pedido: PedidoSuporte) -> Classificacao:
    texto = pedido.texto.lower()

    # 1. Categoria: a primeira que tiver alguma palavra no texto
    categoria = "outro"
    for cat, palavras in PALAVRAS.items():
        if any(p in texto for p in palavras):
            categoria = cat
            break

    # 2. Urgência: SUA PARTE
    urgencia = 2
    if "urgente" in texto:
        urgencia = urgencia + 2 
    if "não consigo" in texto:
        urgencia = urgencia + 1
    if "agora" in texto:
        urgencia = urgencia + 2

    urgencia = min(urgencia, 5)
    
    # 3. Resumo: os primeiros 100 caracteres
    resumo = pedido.texto[:100]

    return Classificacao(categoria=categoria, urgencia=urgencia, resumo=resumo)