import pyautogui
import pytesseract
import time
import random
import cv2
import numpy as np
import sys

# ---- TELEGRAM BOT ----
import requests

TOKEN_TELEGRAM = "8612564734:AAGYPyz5OYAI7TdfQTCWYY_SRMeXqJUrvCo"
CHAT_ID_TELEGRAM = "7176597516"

def enviar_alerta_critica(pokemon_info="Desconocido"):
    """ Envía la notificación al móvil con prioridad alta """
    url = f"https://api.telegram.org/bot{TOKEN_TELEGRAM}/sendMessage"
    mensaje = f"🚨 **¡SHINY ENCONTRADO!** 🚨\n\nEl bot ha detectado una estrella o la palabra Shiny.\n\n✨ Pokémon: {pokemon_info}\n💻 ¡Corre a la PC ahora mismo!"
    
    payload = {
        "chat_id": CHAT_ID_TELEGRAM,
        "text": mensaje,
        "parse_mode": "Markdown"
    }
    
    try:
        requests.post(url, json=payload)
        print("[📱] Notificación enviada a Telegram con éxito.")
    except Exception as e:
        print(f"[!] Error al enviar Telegram: {e}")




# --- CONFIGURACIÓN ---
REGION_NOMBRES = (300, 100, 1300, 300) 
KEYWORDS = ["shiny", "hiny", "★", "shin", "iny", "shny", "5hiny"]

# Estadísticas
hordas_totales = 0
pokemon_vistos = 0

def buscar_shiny():
    screenshot = pyautogui.screenshot(region=REGION_NOMBRES)
    img = np.array(screenshot)
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    _, threshold = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
    texto = pytesseract.image_to_string(threshold, config='--psm 6').lower()
    print(texto)
    return any(clave in texto for clave in KEYWORDS)

def spam_tecla(tecla, duracion_total):
    """ Presiona la tecla repetidamente durante la duración indicada """
    inicio = time.time()
    print(f"Haciendo spam de {tecla}...")
    while (time.time() - inicio) < duracion_total:
        pyautogui.press(tecla)
        # Intervalo muy corto y aleatorio entre pulsaciones (0.01s - 0.05s)
        time.sleep(random.uniform(0.01, 0.05))

def mantener_tecla(tecla, segundos):
    """ Para movimiento (A, S, D, W) sigue siendo mejor mantener """
    variacion = random.uniform(-0.03, 0.03)
    pyautogui.keyDown(tecla)
    time.sleep(max(0.1, segundos + variacion))
    pyautogui.keyUp(tecla)
    time.sleep(0.1)

def ruta_curacion():
    print("\n[⚡] RECARGA RÁPIDA - MODO SPAM")
    # Spam en la Ocarina (tecla 8) para asegurar que se use
    spam_tecla('7', 0.5)
    time.sleep(3.8) # Carga de mapa
    
    # 1. Primer Espacio (3.5s de Spam)
    mantener_tecla('space', 3.5)
    
    # 2. Movimiento normal
    spam_tecla('1', 1)
    #mantener_tecla('s', 1.38)
    mantener_tecla('s', 1.68)
    mantener_tecla("s", 1.34)
#    spam_tecla('1', 0.5)
    mantener_tecla('a', 1.05)
    
    # 3. Segundo Espacio / Enfermera (2.1s de Spam)
    mantener_tecla('space', 2.1)
    
    print("[⚡] CURACIÓN LISTA.")

def secuencia_escape():
    # Spam rápido para asegurar que el comando de huida entre
    spam_tecla('s', 0.2)
    spam_tecla('d', 0.2)
    spam_tecla('space', 0.3)
    time.sleep(2)

# --- BUCLE PRINCIPAL (CRONOMETRADO A 1 HORA) ---
print("--- BOT POKEMMO V13 (1 HORA EXACTA - MODO SPAM) ---")
time.sleep(5)

try:
    # Definimos el tiempo de finalización (1 hora = 3600 segundos)
    TIEMPO_LIMITE = 3600 
    inicio_bot = time.time()
    
    while True:
        tiempo_actual = time.time() - inicio_bot
        
        # 1. FINALIZAR SI PASÓ LA HORA
        if tiempo_actual >= TIEMPO_LIMITE:
            print("\n" + "="*40)
            print("⏳ HORA COMPLETADA. APAGANDO BOT AUTOMÁTICAMENTE.")
            print(f"Total Pokémon vistos: {pokemon_vistos}")
            print("="*40)
            break

        # Ciclo de 6 hordas
        for i in range(1, 7):
            # Verificar tiempo también dentro del ciclo
            if (time.time() - inicio_bot) >= TIEMPO_LIMITE: break
            
            hordas_totales += 1
            pokemon_vistos += 5
            print(f"[{hordas_totales}] Vistos: {pokemon_vistos} | Tiempo: {int(tiempo_actual)}s")
            
            # Spam en Dulce Aroma (tecla 9)
            spam_tecla('9', 0.5)
            
            # Espera horda
            #time.sleep(11.6) 
            # ESPERA EN LLUVIA
            time.sleep(13) 
            
            if buscar_shiny():
                print("\n⭐ SHINY DETECTADO ⭐")
                
                # --- LLAMADA A TELEGRAM ---
                enviar_alerta_critica(pokemon_info="Horda detectada")
                
                # Alarma local en la PC
                for _ in range(30): 
                    print('\a')
                    time.sleep(0.2)
                
                sys.exit()
            
            secuencia_escape()
        
        if (time.time() - inicio_bot) < TIEMPO_LIMITE:
            ruta_curacion()
            time.sleep(random.uniform(2.0, 4.0))
            #time.sleep(1.0)

except KeyboardInterrupt:
    print(f"\nManual: {pokemon_vistos} vistos.")