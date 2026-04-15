import requests
import time

# 🔥 API
API_URL = "https://tipster-8xdi.onrender.com/api/signals/e3f1a9b2-7c4d-4f6e-a1b2-9d8e7f6c5b4a"

# 📲 TELEGRAM
TOKEN = "7577566318:AAEe0ulx9ujlUI-7KStcYBoaPZbQev-JykY"
CHAT_ID = "-1003907767551"

greens = 0
reds = 0

# 📩 enviar mensagem
def enviar(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.get(url, params={"chat_id": CHAT_ID, "text": msg})

# 🎨 converter cor
def cor(x):
    if x == "R":
        return "🔵 VISITANTE"
    elif x == "L":
        return "🔴 CASA"
    else:
        return "⚪ EMPATE"

# 🧠 ESTRATÉGIAS PROFISSIONAIS
def estrategia(hist):
    if len(hist) < 4:
        return None

    # pegar últimos
    a, b, c, d = hist[0], hist[1], hist[2], hist[3]

    # 🔁 ALTERNÂNCIA 1-1 (R L R L)
    if a != b and b != c and c != d:
        return "L" if a == "R" else "R"

    # 🔁 ESPELHO (R L R)
    if a == c and a != b:
        return "L" if a == "R" else "R"

    # 🌊 SURF 1-3-1 (R R R L ou L L L R)
    if a == b == c and d != a:
        return d  # entra na quebra

    return None

while True:
    try:
        # 📊 pegar dados
        r = requests.get(API_URL)
        data = r.json()

        # histórico sem empate
        historico = [x["signal"] for x in data if x["signal"] != "Tie"]

        entrada = estrategia(historico)

        # só entra se tiver sinal
        if entrada:
            enviar(f"""
🚨 ENTRADA CONFIRMADA

🏆 Football Studio

📍 Últimos:
{" ".join(["🔵" if x=="R" else "🔴" for x in historico[:5]])}

🎯 APOSTAR NA COR:
{cor(entrada)}

❌ SEM GALE
""")

            # ⏳ esperar próximo resultado (curto, sem fixar 4min)
            time.sleep(20)

            r2 = requests.get(API_URL)
            data2 = r2.json()

            resultado_sinal = data2[0]["signal"]

            # 📊 resultado
            if resultado_sinal == entrada:
                greens += 1
                res = "🟢 GREEN"
            else:
                reds += 1
                res = "🔴 RED"

            enviar(f"""
📊 RESULTADO: {res}

🎯 Entrada: {cor(entrada)}
📊 Saiu: {cor(resultado_sinal)}

📊 PLACAR:
🟢 {greens} | 🔴 {reds}
""")

        else:
            print("Sem entrada...")

    except Exception as e:
        print("Erro:", e)

    # ⏱️ loop leve (não trava)
    time.sleep(10)