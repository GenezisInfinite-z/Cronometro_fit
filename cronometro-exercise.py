import time
import pyfiglet  # pip install pyfiglet

# ========================
# Configurações do treino
# ========================
tempo_sequencia = 4   # segundos por sequência de exercício
quantidade_seq = 4     # quantas sequências no total
tempo_descanso = 3    # segundos de descanso entre sequências
# ========================

# Cores ANSI
VERDE = "\033[92m"
AZUL = "\033[94m"
AMARELO = "\033[93m"
RESET = "\033[0m"

def mostrar_tempo(segundos, cor):
    """Mostra contagem de segundos em fonte grande e cor."""
    for i in range(1, segundos + 1):
        print("\033c", end="")  # limpa tela no terminal
        texto = pyfiglet.figlet_format(str(i))
        print(cor + texto + RESET)
        time.sleep(1)

def treino():
    for seq in range(1, quantidade_seq + 1):
        print(f"{AZUL}Sequência {seq}/{quantidade_seq}{RESET} — {VERDE}Exercício!{RESET}")
        mostrar_tempo(tempo_sequencia, VERDE)
        
        if seq < quantidade_seq:
            print(f"{AZUL}Descanso!{RESET}")
            mostrar_tempo(tempo_descanso, AMARELO)
    
    print("\nTreino finalizado!")

if __name__ == "__main__":
    treino()
