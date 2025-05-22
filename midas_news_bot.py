import requests
from bs4 import BeautifulSoup
import time

# 🧠 Troca aqui pelo seu token e seu canal
TOKEN = 'SEU_TOKEN_AQUI'
CANAL = '@SEU_CANAL_AQUI'

def enviar_noticia(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {'chat_id': CANAL, 'text': msg}
    requests.post(url, data=data)

def buscar_noticias():
    url = 'https://www.coindesk.com/'
    r = requests.get(url)
    soup = BeautifulSoup(r.text, 'html.parser')
    blocos = soup.find_all('h4')
    noticias = [n.text.strip() for n in blocos if len(n.text.strip()) > 30]
    return noticias[:5]

def main():
    noticias_enviadas = set()
    while True:
        print("🔎 Procurando notícias novas...")
        novas = buscar_noticias()
        for noticia in novas:
            if noticia not in noticias_enviadas:
                enviar_noticia(f"📰 {noticia}")
                noticias_enviadas.add(noticia)
        time.sleep(1800)  # espera 30 minutos

if __name__ == '__main__':
    main()
