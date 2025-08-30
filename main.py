import numpy as np
import matplotlib.pyplot as plt
import sys

# regime permanente
# variáveis camada 1
l1 = 0.05 #m
k1 = 50 #25W/m.K

# variáveis camada 2
l2 = 0.1 #m
k2 = 25 #50W/m.K

# temperatura de contorno e intermediária
t0 = 200 # temperatura em x=0 (celsius)
ti = 120 # temperatura na interface (entre l1 e l2)
tl = 50 # temperatura no final da camada 2 (x = l1+l2)

# equação da 1 camada
q1 = k1 * (t0 - ti)/l1

# equação da 2 camada
q2 = k2 * (ti - tl)/l2

# Encontrando temperatura em qualquer ponto T(x)
q = q1
def encontrar_temperatura(x):
    if 0 <= x <= l1:
        # T(x) = t₀ - (q / k₁) * x
        temperatura = t0 - (q / k1) * x
        return temperatura
    
    elif l1 < x <= (l1 + l2):
        # T(x) = tᵢ - (q / k₂) * (x - l₁)
        temperatura = ti - (q/k2) * (x - l1)
        return temperatura
    
    else:
        return "Posição fora do material"



# testando funções
print("\n--- Testando função ---")
posicao_x = float(input("Digite um valor no eixo x, para encontrar a temperatura (de 0 à 0.1 (m)): "))
if posicao_x > (l1 + l2):
    print("Posição fora do eixo x")
    sys.quit()
else:
    print(f"A temperatura em x={posicao_x}m é: {encontrar_temperatura(posicao_x):.2f}ºC")

print(f"O valor da temperatura em Ti é: {ti}")

rodar_grafico = input("Deseja printar o gráfico? [S/N]: ").strip().upper()
if rodar_grafico == "N":
    sys.exit()
if rodar_grafico == "S":
    # GRÁFICO
    eixo_x = np.linspace(0, l1 + l2, 200)

    eixo_y_temperatura = []
    for ponto_x in eixo_x:
        temperatura_calculada = encontrar_temperatura(ponto_x)
        eixo_y_temperatura.append(temperatura_calculada)

    # CRIAR INTERFACE
    plt.figure(figsize=(10, 6)) 
    plt.plot(eixo_x, eixo_y_temperatura, linewidth=2, label='Perfil de Temperatura')
    plt.axvline(x=l1, color='red', linestyle='--', label=f'Interface em x={posicao_x}m')
    plt.title('Perfil de Temperatura em Parede Composta', fontsize=16)
    plt.xlabel('Posição (m)', fontsize=12)
    plt.ylabel('Temperatura (°C)', fontsize=12)
    plt.legend()
    plt.grid(True) 
    plt.show()
else:
    print("Comando Inválido")