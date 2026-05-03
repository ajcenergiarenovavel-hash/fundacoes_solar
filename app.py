import math

def calcular_fundacao():
    print("--- Calculadora de Fundação: Estruturas Solar Solo ---")
    
    # Entradas de Dados
    n_perfuracoes = int(input("Número de perfurações: "))
    profundidade = float(input("Profundidade da perfuração (m): "))
    diametro_cm = float(input("Diâmetro da perfuração (cm): "))
    
    print("\nSugestões de FCK para Fundações:")
    print("1. FCK 20 MPa (Uso comum em solos firmes)")
    print("2. FCK 25 MPa (Recomendado pela maioria dos projetistas)")
    print("3. FCK 30 MPa (Ambientes mais agressivos ou cargas elevadas)")
    fck_selecionado = input("Digite o FCK desejado (ex: 25): ")

    usa_armadura = input("Vai utilizar armadura de ferro? (S/N): ").upper()
    
    # Cálculos Geométricos
    raio = (diametro_cm / 100) / 2
    volume_unidade = math.pi * (raio**2) * profundidade
    volume_total = volume_unidade * n_perfuracoes
    
    # Coeficiente de perda (10% extra para irregularidades no solo)
    volume_com_perda = volume_total * 1.10

    # Cálculo Estimado de Armadura (Simplificado para estimativa)
    peso_ferro_total = 0
    if usa_armadura == 'S':
        # Estimativa de 80kg de aço por m³ de concreto para estacas leves
        peso_ferro_total = volume_total * 80 

    # Exibição dos Resultados
    print("\n" + "="*30)
    print("RESUMO DO PROJETO")
    print(f"Total de Concreto: {volume_total:.2f} m³")
    print(f"Volume p/ Pedido (10% perda): {volume_com_perda:.2f} m³")
    print(f"Resistência do Concreto: {fck_selecionado} MPa")
    
    if usa_armadura == 'S':
        print(f"Estimativa de Aço (CA-50/60): {peso_ferro_total:.2f} kg")
    else:
        print("Tipo: Concreto Simples (Sem armadura)")
    print("="*30)

if __name__ == "__main__":
    calcular_fundacao()
