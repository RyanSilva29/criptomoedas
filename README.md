# Crypto Price Monitor CLI

Um monitor de cotação de criptomoedas em tempo real via linha de comando. O projeto consome dados da API pública do CoinGecko, formata os valores financeiros e emite alertas visuais caso os ativos atinjam patamares configurados.

## 🚀 Funcionalidades
- Integração com API REST externa (`CoinGecko API`).
- Monitoramento contínuo utilizando estruturas de repetição (`While Loops`).
- Tratamento robusto de erros e exceções de conexão de rede.
- Sistema de gatilho de alertas baseado em limites financeiros predefinidos.

## 🛠️ Tecnologias Utilizadas
- **Python 3** (Módulos nativos: `urllib.request`, `json`, `time`, `datetime`)

## 📋 Como Executar o Projeto

1. Clone o repositório:
   ```bash
   git clone https://github.com
   ```
2. Execute o arquivo diretamente (não requer instalação de dependências externas):
   ```bash
   python monitor.py
   ```
3. Para encerrar o monitoramento, pressione `Ctrl + C` no terminal.
