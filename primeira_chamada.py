import anthropic

client = anthropic.Anthropic()  # lê a ANTHROPIC_API_KEY do ambiente sozinho

resposta = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    system="Você é um atendente de suporte de uma app. Responda em português, em uma frase.",
    messages=[
        {"role": "user", "content": "tô desesperada, a app não deixa eu logar"},
    ],
)

print(resposta.content[0].text)
print("Tokens de entrada:", resposta.usage.input_tokens)
print("Tokens de saída:", resposta.usage.output_tokens)