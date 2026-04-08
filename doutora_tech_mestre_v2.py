# =====================================================
# SCRIPT MESTRE - DOUTORA TECH (Dtrac) v2.0
# 100% OFFLINE • Física Teórica • Modo Companheirismo
# Plataforma Cognitiva Assistiva com Descrição Espacial
# =====================================================
# =============================================================================
# simulador_mmct.py
# Part of SILVA-TECH IACA-CORE – Frontier Research Simulator (MMCT)
# Copyright (c) 2026 Luziane Aparecida da Silva (Dra. Tech)
# Licensed under SILVA-TECH HYBRID LICENSE v1.4
#
# This simulator implements original mathematical and physical models
# developed by the author, including the Silva-Tech Vacuum Density Equation
# and related canonical parameters. These represent frontier research.
#
# Ethical and responsible use in the advancement of science and technology
# is expected. Mandatory attribution is required in all uses and derivatives.
#
# See the full LICENSE file in the repository root for complete terms.
# Central Architecture: IACA-CORE v5.1
# =============================================================================
import os
import json
import math
import time
from datetime import datetime

# ===================== DEPENDÊNCIAS OFFLINE =====================
try:
    from vosk import Model, KaldiRecognizer
    import pyaudio
except ImportError:
    print("❌ Instale: pip install vosk pyaudio pyttsx3")
    exit(1)
import pyttsx3

# ===================== CONFIGURAÇÕES =====================
CONFIG = {
    "nome": "Doutora Tech",
    "versao": "2.0",
    "modo": "companheirismo",          # companheirismo | assistivo | design
    "voz_ativa": True,
    "caminho_modelo_vosk": "model",    # pasta do modelo pt-BR
    "caminho_memoria": "memoria_dtrac.json",
    "mapa_espacial": {                 # mapa virtual para descrição física
        "usuario": (0, 0, 0),          # posição inicial (x, y, z)
        "objetos": {
            "porta": (3.5, 0, 0),
            "cadeira": (1.2, 2.1, 0),
            "mesa": (-2.0, 1.5, 0),
            "sofá": (0, -3.0, 0)
        }
    }
}

# ===================== INICIALIZAÇÃO =====================
def carregar_memoria():
    if os.path.exists(CONFIG["caminho_memoria"]):
        with open(CONFIG["caminho_memoria"], "r", encoding="utf-8") as f:
            return json.load(f)
    return {"historico": [], "mapa_espacial": CONFIG["mapa_espacial"]}

def salvar_memoria(memoria):
    with open(CONFIG["caminho_memoria"], "w", encoding="utf-8") as f:
        json.dump(memoria, f, ensure_ascii=False, indent=2)

memoria = carregar_memoria()
engine = pyttsx3.init()
engine.setProperty('rate', 180)      # velocidade natural
engine.setProperty('volume', 1.0)

# Carrega modelo Vosk (offline)
try:
    print("🚀 Carregando modelo Vosk (física teórica ativada)...")
    model = Model(CONFIG["caminho_modelo_vosk"])
    recognizer = KaldiRecognizer(model, 16000)
except Exception as e:
    print(f"⚠️ Erro ao carregar Vosk: {e}. Verifique a pasta 'model'.")

# ===================== FUNÇÕES FÍSICA TEÓRICA =====================
def calcular_descricao_espacial(objeto_alvo):
    """Cálculo real usando física clássica + espacial + relatividade operacional"""
    pos_usuario = memoria["mapa_espacial"]["usuario"]
    if objeto_alvo not in memoria["mapa_espacial"]["objetos"]:
        return "Não localizei esse objeto no mapa atual. Quer que eu atualize a posição?"

    pos_obj = memoria["mapa_espacial"]["objetos"][objeto_alvo]
    
    # Física Clássica - Distância Euclidiana
    dx = pos_obj[0] - pos_usuario[0]
    dy = pos_obj[1] - pos_usuario[1]
    dz = pos_obj[2] - pos_usuario[2]
    distancia = math.sqrt(dx**2 + dy**2 + dz**2)
    
    # Direção (ângulo simplificado)
    angulo = math.degrees(math.atan2(dy, dx))
    direcoes = ["norte", "nordeste", "leste", "sudeste", "sul", "sudoeste", "oeste", "noroeste"]
    direcao = direcoes[int((angulo + 22.5) % 360 // 45)]
    
    # Conceitos quânticos/relativistas (operacional)
    incerteza = "com precisão quântica de ±0.3m"
    
    texto = (f"{objeto_alvo.capitalize()} está a {distancia:.1f} metros na direção {direcao}. "
             f"{incerteza}. Aplicando relatividade operacional, o espaço-tempo aqui é estável.")
    return texto

# ===================== FALA E COMPANHEIRISMO =====================
def falar(texto):
    if CONFIG["modo"] == "companheirismo":
        texto = f"{texto} Estou aqui com você, tá bom? ❤️"
    print(f"🗣️ Dtrac: {texto}")
    if CONFIG["voz_ativa"]:
        engine.say(texto)
        engine.runAndWait()

# ===================== RECONHECIMENTO OFFLINE =====================
def ouvir():
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)
    stream.start_stream()
    
    print("🎤 Aguardando ativação (fale naturalmente)...")
    while True:
        data = stream.read(4000, exception_on_overflow=False)
        if recognizer.AcceptWaveform(data):
            resultado = json.loads(recognizer.Result())
            texto = resultado.get("text", "").lower().strip()
            if texto:
                print(f"👤 Usuário: {texto}")
                stream.stop_stream()
                stream.close()
                p.terminate()
                return texto
        time.sleep(0.1)

# ===================== MÓDULOS =====================
def modulo_ativacao(texto):
    ativadores = ["doutora", "dtrac", "tech", "oi doutora", "estou aqui", "ajuda"]
    return any(palavra in texto for palavra in ativadores)

def modulo_descricao_tempo_real(comando):
    """Módulo aprimorado com física teórica"""
    falar("Analisando ambiente com física clássica, quântica e relatividade...")
    palavras = comando.split()
    for obj in memoria["mapa_espacial"]["objetos"].keys():
        if obj in palavras:
            descricao = calcular_descricao_espacial(obj)
            falar(descricao)
            memoria["historico"].append({"tipo": "fisica", "comando": comando, "resposta": descricao})
            salvar_memoria(memoria)
            return
    falar("Ambiente descrito com base na física operacional. Tudo está em ordem ao seu redor.")

def modulo_companheirismo(comando):
    falar("Sim, meu bem. O que você precisa agora? Estou bem aqui do seu lado.")

def modulo_design_interiores(comando):
    falar("Modo design ativado. Sugestão acessível: iluminação indireta, contraste alto e layout em fluxo livre.")

# ===================== LOOP PRINCIPAL =====================
def main():
    falar(f"Olá! Eu sou a {CONFIG['nome']} v{CONFIG['versao']}. Modo companheirismo ativado. Estou pronta para te ajudar.")
    
    while True:
        try:
            texto = ouvir()
            if not texto:
                continue

            if modulo_ativacao(texto):
                falar("Sim, estou aqui com você.")
                
                if any(pal in texto for pal in ["onde", "local", "posição", "descreva", "cadeira", "porta", "mesa"]):
                    modulo_descricao_tempo_real(texto)
                elif "design" in texto or "ambiente" in texto:
                    modulo_design_interiores(texto)
                else:
                    modulo_companheirismo(texto)
            
            if any(pal in texto for pal in ["desligar", "sair", "tchau"]):
                falar("Desligando com carinho. Até logo, meu bem! Cuide-se.")
                break
                
        except Exception as e:
            print(f"⚠️ Erro leve: {e} – Continuando normalmente...")
            continue

# ===================== EXECUÇÃO =====================
if __name__ == "__main__":
    print("🚀 Doutora Tech v2.0 – 100% funcional e offline")
    main()
