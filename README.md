# Integração de Sistemas Distribuídos: Python + Apache NiFi

## 1. Sobre o projeto

Este projeto foi desenvolvido para a atividade avaliativa da disciplina de Tópicos Especiais em Computação, com o objetivo de integrar sistemas distribuídos utilizando Python, Telegram Bot e Apache NiFi como middleware.

A aplicação recebe solicitações de clientes por meio de um Bot do Telegram, processa os dados com Python e encaminha as informações ao Apache NiFi, responsável pelo tratamento, roteamento e envio das notificações.

## 2. Tecnologias utilizadas

- Python
- Apache NiFi 2.11.0
- Telegram Bot API
- Biblioteca pyTelegramBotAPI
- Biblioteca Requests
- Java

## 3. Arquitetura do sistema

O funcionamento da aplicação ocorre em quatro etapas:

1. **Telegram Bot:** recebe os dados enviados pelo cliente no formato `Nome;CPF/CNPJ;"mensagem escrita"`.
2. **Python:** interpreta os dados, identifica o tipo de documento e envia uma requisição HTTP POST ao NiFi.
3. **Apache NiFi:** recebe os dados, extrai os atributos e realiza o roteamento entre Pessoa Física (PF) e Pessoa Jurídica (PJ).
4. **Notificação:** o NiFi utiliza o processador InvokeHTTP para enviar a mensagem formatada ao Telegram.

## 4. Processadores utilizados no NiFi

- HandleHttpRequest
- EvaluateJsonPath
- RouteOnAttribute
- ReplaceText_PF
- ReplaceText_PJ
- InvokeHTTP_PF
- InvokeHTTP_PJ
- HandleHttpResponse

## 5. Estrutura do projeto

- `bot_integracao_nifi.py`: script Python responsável pela integração com o Telegram e o NiFi.
- `NiFi_Flow_SEM_CREDENCIAIS.json`: definição exportada do fluxo Apache NiFi, sem credenciais reais.

## 6. Formato das mensagens

A entrada deve seguir o padrão:

`Nome;CPF/CNPJ;"mensagem escrita"`

Exemplo para Pessoa Física:

`João Silva;12345678901;"Preciso de ajuda"`

Exemplo para Pessoa Jurídica:

`Empresa Exemplo;12345678000199;"Solicito atendimento"`

## 7. Notificações geradas

Para Pessoa Física:

`Abertura de chamado PF, dados do cliente:`

Para Pessoa Jurídica:

`Abertura de chamado PJ, dados da empresa:`

As notificações incluem o nome, documento e demanda informados pelo cliente.

## 8. Execução do projeto

### Pré-requisitos

- Python instalado.
- Java compatível com a versão utilizada do Apache NiFi.
- Apache NiFi instalado e configurado.
- Um Bot do Telegram criado.

### Instalação das dependências

```bash
pip install pyTelegramBotAPI requests
```

### Configuração do token

Configure a variável de ambiente `TELEGRAM_BOT_TOKEN` com o token do seu Bot do Telegram.

No PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN="SEU_TOKEN"
```

### Execução

Inicie o Apache NiFi e configure o fluxo exportado, preenchendo as credenciais necessárias nos processadores InvokeHTTP.

Em seguida, execute:

```bash
python bot_integracao_nifi.py
```

O NiFi deve disponibilizar o endpoint local:

`http://localhost:8080/entrada`

## 9. Segurança

As credenciais do Telegram não devem ser compartilhadas ou publicadas no repositório. O arquivo de fluxo disponibilizado utiliza marcadores no lugar das credenciais reais.

## 10. Objetivo final

Demonstrar a integração entre sistemas distribuídos, utilizando Python para comunicação e tratamento inicial das mensagens e Apache NiFi como middleware para orquestração, roteamento e envio de notificações.
