
import os
import csv
import requests
import telebot

# ==========================================
# CONFIGURAÇÕES
# ==========================================

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError ("configure o token do telegram")
# Endereço provisório: ajustaremos quando configurarmos o NiFi.
NIFI_URL = "http://localhost:8080/entrada"

bot = telebot.TeleBot(TOKEN)


# ==========================================
# COMANDO INICIAL
# ==========================================

@bot.message_handler(commands=["start"])
def iniciar(message):
    print("Chat ID do destinatário:", message.chat.id)
    bot.reply_to(
        message,
        'Olá! Envie seus dados no seguinte formato:\n\n'
        'Nome;CPF;"mensagem escrita"\n\n'
        'Exemplo:\n'
        'João Silva;12345678901;"Preciso de ajuda"'
    )


# ==========================================
# INTERPRETAÇÃO DOS DADOS
# ==========================================

def interpretar_mensagem(texto):

    try:
        dados = next(csv.reader(
            [texto],
            delimiter=";",
            quotechar='"',
            strict=True
        ))

        if len(dados) != 3:
            raise ValueError("Formato incorreto. São necessários três campos.")

        nome, documento, demanda = [campo.strip() for campo in dados]

        # Remove caracteres que não sejam números do documento.
        documento = "".join(
            caractere for caractere in documento
            if caractere.isdigit()
        )

        if not nome or not demanda:
            raise ValueError("Nome e demanda são obrigatórios.")

        if len(documento) == 11:
            tipo_pessoa = "PF"

        elif len(documento) == 14:
            tipo_pessoa = "PJ"

        else:
            raise ValueError("O documento deve possuir 11 dígitos (CPF) ou 14 dígitos (CNPJ).")

        return {
            "nome": nome,
            "documento": documento,
            "demanda": demanda,
            "tipo_pessoa": tipo_pessoa
        }

    except (ValueError, csv.Error) as erro:
        raise ValueError(str(erro))


# ==========================================
# ENVIO DOS DADOS PARA O APACHE NIFI
# ==========================================

def enviar_para_nifi(dados):

    resposta = requests.post(
        NIFI_URL,
        json=dados,
        headers={"Content-Type": "application/json"},
        timeout=15
    )

    resposta.raise_for_status()

    return resposta


# ==========================================
# RECEBIMENTO DAS MENSAGENS
# ==========================================

@bot.message_handler(content_types=["text"])
def receber_mensagem(message):

    texto = message.text.strip()

    try:
        dados = interpretar_mensagem(texto)

        enviar_para_nifi(dados)

        bot.reply_to(
            message,
            "Seus dados foram encaminhados com sucesso!\n"
            "Aguarde o processamento do seu chamado."
        )

        print("Dados encaminhados ao NiFi:")
        print({
            "nome": dados["nome"],
            "tipo_pessoa": dados["tipo_pessoa"]
        })

    except ValueError as erro:

        bot.reply_to(
            message,
            f"Erro nos dados enviados: {erro}\n\n"
            'Utilize o formato:\n'
            'Nome;CPF;"mensagem escrita"'
        )

    except requests.RequestException as erro:

        print("Erro na comunicação com o NiFi:", erro)

        bot.reply_to(
            message,
            "Não foi possível encaminhar sua solicitação. "
            "Tente novamente mais tarde."
        )


# ==========================================
# EXECUÇÃO DO BOT
# ==========================================

if __name__ == "__main__":

    if not TOKEN:
        raise RuntimeError(
            "Configure a variável de ambiente TELEGRAM_BOT_TOKEN."
        )

    print("Bot iniciado. Aguardando mensagens...")

    bot.infinity_polling()
