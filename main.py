import time
import urllib.request
import json
from datetime import datetime

URL_API = "https://coingecko.com"

def buscar_precos():
    try:
        # Requisição HTTP nativa sem necessidade de instalar a biblioteca requests
        req = urllib.request.Request(URL_API, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resposta:
            dados = json.loads(resposta.read().decode())
            return dados
    except Exception as e:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Erro ao conectar à API: {e}")
        return None

def monitorar(limite_alerta_btc, intervalo=10):
    print(f"Iniciando monitoramento. Alerta definido para BTC abaixo de: ${limite_alerta_btc:,.2f}")
    print("-" * 50)
    
    try:
        while True:
            dados = buscar_precos()
            if dados:
                btc_preco = dados['bitcoin']['usd']
                eth_preco = dados['ethereum']['usd']
                agora = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                
                print(f"[{agora}] BTC: ${btc_preco:,.2f} | ETH: ${eth_preco:,.2f}")
                
                if btc_preco < limite_alerta_btc:
                    print(f"⚠️ ALERTA: Bitcoin caiu abaixo de ${limite_alerta_btc:,.2f}! Preço atual: ${btc_preco:,.2f}")
            
            time.sleep(intervalo)
    except KeyboardInterrupt:
        print("\nMonitoramento encerrado pelo usuário.")

if __name__ == "__main__":
    # Define o preço limite de alerta e o intervalo de checagem em segundos
    monitorar(limite_alerta_btc=60000, intervalo=15)
