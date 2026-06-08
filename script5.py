import random
import os
import time

# Banco de dados simulado da nossa Startup (Preços das licenças de software)
PRECOS_LICENCA = {"basic": 150, "pro": 450, "enterprise": 1200}


def processar_ia(mensagem_usuario):
    """
    Simula o cérebro de uma IA procurando intenções e palavras-chave.
    Retorna o tipo de assunto detectado na mensagem do cliente.
    """
    texto = mensagem_usuario.lower()

    if 'preço' in texto or 'valor' in texto or 'quanto custa' in texto:
        return "PRECO"
    elif 'ajuda' in texto or 'suporte' in texto or 'bug' in texto:
        return "SUPORTE"
    elif 'comprar' in texto or 'assinar' in texto:
        return "VENDAS"
    else:
        return "DESCONHECIDO"


def responder_cliente(nome, intencao, mensagem_original):
    """
    Recebe a decisão da IA e gera a resposta comercial perfeita em tempo real.
    """
    print('------------------------------------------------------------')
    print(f' IA RESPONDE PARA {nome.upper()}:')
    print('------------------------------------------------------------')

    if intencao == "PRECO":
        print(
            f"Olá! Nossa licença Basic custa R$ {PRECOS_LICENCA['basic']}, a Pro custa R$ {PRECOS_LICENCA['pro']} e a Enterprise R$ {PRECOS_LICENCA['enterprise']} por mês.")

    elif intencao == "SUPORTE":
        protocolo = random.randint(10000, 99999)
        print(f"Entendido. Abri um chamado de Suporte sob o Protocolo #{protocolo}.")
        print("Um engenheiro humano entrará em contato em até 10 minutos.")

    elif intencao == "VENDAS":
        print("Excelente escolha! Gerando o link de pagamento criptografado via Pix...")
        print("Acesse: hotmart.com.br/sua-startup-secreta-de-sucesso")

    else:
        print("Não consegui identificar sua intenção com precisão.")
        print("Pode digitar novamente sendo mais direto? (Ex: preço, ajuda, comprar)")

    print('------------------------------------------------------------')

os.system('cls' if os.name == 'nt' else 'clear')

print('_______________________________________________________________________________________________________________')
print('                               🛡️ SISTEMA CORE DE IA - STARTUP V1.0 (ATIVO) 🛡️')
print('_______________________________________________________________________________________________________________')

nome_cliente = input("Digite o nome do cliente que acabou de chamar no WhatsApp: ")

while True:
    mensagem = input(f"💬 [{nome_cliente} diz]: ")

    if mensagem.lower() == 'sair' or mensagem.lower() == 'tchau':
        print(f"Chat encerrado com {nome_cliente}. Salvando logs no banco de dados...")
        time.sleep(1.5)  # Simula o computador salvando os arquivos na nuvem
        break

    intencao_detectada = processar_ia(mensagem)

    print("IA processando a mensagem...")
    time.sleep(0.8)

    # Roda a função de resposta baseada no diagnóstico da IA
    responder_cliente(nome_cliente, intencao_detectada, mensagem)




