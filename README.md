# 🎯 Bot de Adivinhação no Telegram

Um bot interativo feito em **Python** para o Telegram onde o jogador precisa descobrir qual número secreto o bot escolheu!

---

## 🎮 Como o jogo funciona

1. Inicie uma conversa com o bot no Telegram.
2. O bot sorteia um número secreto e desafia você a acertar.
3. Digite o seu palpite (apenas números).
4. O bot verifica a sua resposta:
   - ❌ **Errou ou digitou algo inválido:** Ele avisa e pede uma nova tentativa.
   - 🎉 **Acertou:** Ele comemora com você e encerra a rodada!

---

## 🛠️ Tecnologias utilizadas

- [Python 3](https://python.org)
- [pyTelegramBotAPI (`telebot`)](https://github.com) — Biblioteca para integração com a API do Telegram.
- [emoji](https://pypi.org) — Para deixar as respostas do bot mais divertidas.
- [python-dotenv](https://pypi.org) — Para carregar o token do bot com segurança.

---

## 🚀 Como rodar o projeto na sua máquina

### 1. Clone o repositório
```bash
git clone https://github.com/andre-polares/TeleBot-Advinhe-o-Numero
```

### 2. Instale as dependências
```bash
pip install pyTelegramBotAPI emoji python-dotenv
```

### 3. Configure o Token do Bot
1. Crie um arquivo chamado `.env` na raiz do projeto.
2. Adicione o token gerado pelo [@BotFather](https://t.me) dentro dele:
```env
TELEGRAM_TOKEN = 'seu_token_aqui'
```

### 4. Execute o bot
```bash
python g-bot.py
```

---

## 📁 Estrutura do Projeto

```text
├── g-bot.py        # Código principal do bot
├── .gitignore      # Arquivos ignorados pelo Git (como o .env e a .venv)
└── README.md       # Documentação do projeto
```
