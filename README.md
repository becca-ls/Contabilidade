# Bot de Controle Financeiro no Telegram

Este projeto é um **bot do Telegram** que permite registrar receitas e despesas diretamente pelo chat.  
Os dados são salvos automaticamente em uma planilha do **Google Sheets**, que pode ser usada para criar relatórios ou dashboards.

---

## 📌 Funcionalidades
- Registrar **despesas** enviando:  
  ```
  descrição valor
  ```
  Exemplo:
  ```
  mercado 12,50
  ```
- Registrar **receitas** enviando:  
  ```
  receita descrição valor
  ```
  Exemplo:
  ```
  receita salário 3500
  ```
- Consultar saldo com:
  ```
  /saldo
  ```

---

## 🚀 Como usar

> **Importante:** Cada pessoa que for usar este projeto precisa criar:
> - Uma nova planilha no Google Sheets
> - Suas próprias credenciais no Google Cloud
> - Seu próprio bot no Telegram
> - Seu próprio arquivo `.env`

### 1️⃣ Clonar o repositório
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

### 2️⃣ Criar e ativar um ambiente virtual
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

### 3️⃣ Instalar dependências
```bash
pip install -r requirements.txt
```

---

## 🔑 Configuração do Google Sheets

1. **Criar planilha no Google Sheets**  
   - Acesse: https://docs.google.com/spreadsheets  
   - Crie uma nova planilha  
   - Copie o **ID da planilha** (o código entre `/d/` e `/edit` na URL)

2. **Criar credenciais no Google Cloud**
   - Vá em: https://console.cloud.google.com/
   - Crie um projeto ou use um existente
   - Habilite as APIs:
     - Google Sheets API
     - Google Drive API
   - Vá em **Credenciais** → **Criar credenciais** → **Conta de serviço**
   - Após criar, clique nela e vá em **Chaves** → **Adicionar chave** → **JSON**
   - Baixe o arquivo e salve na pasta do projeto como `credentials.json`

3. **Compartilhar planilha com a conta de serviço**
   - No `credentials.json`, pegue o valor do campo `"client_email"`
   - Compartilhe a planilha com esse e-mail com permissão de **Editor**

---

## 🤖 Configuração do Bot no Telegram

1. Abra o **Telegram**
2. Pesquise por **BotFather**
3. Envie `/newbot` e siga as instruções
4. Copie o **token** gerado

---

## ⚙️ Configuração do `.env`

Crie um arquivo `.env` na raiz do projeto:
```env
TELEGRAM_TOKEN=SEU_TOKEN_AQUI
SPREADSHEET_ID=ID_DA_PLANILHA
GOOGLE_CREDENTIALS_JSON=credentials.json
```

---

## ▶️ Rodando o bot
```bash
python bot.py
```
O bot ficará ativo aguardando mensagens no Telegram.

---

## 📊 Dicas para análise dos dados
- Abra a planilha no Google Sheets
- Use gráficos e tabelas para criar um **dashboard**
- Ou conecte o Google Sheets no Power BI / Data Studio para visualizações mais avançadas

---

## 🛠 Tecnologias utilizadas
- Python
- python-telegram-bot
- gspread
- Google Sheets API
- Google Drive API

---

## 📄 Licença
Este projeto está sob a licença MIT.  
Sinta-se livre para usar e modificar.
