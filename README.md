# Bot Conversor de Moedas no Telegram

Bot para Telegram desenvolvido em Python que converte valores de Real (BRL) para Dólar Americano (USD) e Euro (EUR) por meio de botões interativos no chat.

## Estrutura do Projeto

```text
├── g-bot.py       # Código-fonte principal do bot
├── .env           # Arquivo com o token de autenticação (não versionado)
└── README.md      # Documentação e instruções de uso
```

## Funcionalidades

- **Menu inicial (`/start`):** Exibe uma mensagem de boas-vindas e os botões `Real para Dólar` e `Real para Euro`.
- **Conversão para Dólar (USD):** Divide o valor digitado pela cotação fixa de `5.60`.
- **Conversão para Euro (EUR):** Divide o valor digitado pela cotação fixa de `6.00`.
- **Tratamento de entradas:** Converte vírgulas em pontos automaticamente (ex: `50,00` ou `50.00`) e exibe uma instrução de reinício caso o usuário envie texto não numérico.
- 
## Requisitos e Dependências

- Python 3.x
- Bibliotecas necessárias:
  - `pyTelegramBotAPI`
  - `python-dotenv`
  - `emoji`

## Instalação e Configuração

1. **Instale as dependências:**
   ```bash
   pip install pyTelegramBotAPI python-dotenv emoji
   ```

2. **Configure o token do bot:**
   Crie um arquivo chamado `.env` na raiz do projeto e insira o token obtido via [@BotFather](https://t.me):
   ```env
   TELEGRAM_TOKEN=seu_token_aqui
   ```

3. **Inicie o bot:**
   ```bash
   python g-bot.py
   ```
   A mensagem `Bot rodando...` será exibida no terminal confirmando que o serviço está ativo.

## Instruções de Uso no Telegram

1. Abra a conversa com o bot e envie o comando `/start`.
2. Selecione uma das opções exibidas: **Real para Dólar** ou **Real para Euro**.
3. Digite o valor numérico em Reais e envie a mensagem.
4. O bot responderá com o valor formatado com duas casas decimais:
   - Exemplo Dólar: `R$ 100.00 equivale a U$D 17.86`
   - Exemplo Euro: `R$ 100.00 equivale a EUR 16.67`
5. Em caso de entrada inválida, envie `/start` novamente para reiniciar a operação.
