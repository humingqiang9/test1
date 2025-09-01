"""
Módulo para cálculo de juros simples.
"""

def calcular_juros_simples(capital, taxa, tempo):
    """
    Calcula o montante final usando juros simples.
    
    Formula: M = P * (1 + (r * t))
    Onde:
        M = Montante final
        P = Capital inicial
        r = Taxa de juros (em decimal)
        t = Tempo (em períodos)
        
    Args:
        capital (float): O capital inicial
        taxa (float): A taxa de juros (ex: 0.05 para 5%)
        tempo (float): O tempo (em períodos)
        
    Returns:
        float: O montante final após aplicar os juros simples
    """
    montante = capital * (1 + (taxa * tempo))
    return montante

# Exemplo de uso
if __name__ == "__main__":
    capital_inicial = 1000.0
    taxa_juros = 0.05  # 5% ao período
    periodo_tempo = 2  # 2 períodos
    
    montante_final = calcular_juros_simples(capital_inicial, taxa_juros, periodo_tempo)
    juros = montante_final - capital_inicial
    
    print(f"Capital inicial: R$ {capital_inicial:.2f}")
    print(f"Taxa de juros: {taxa_juros*100:.2f}%")
    print(f"Período: {periodo_tempo} períodos")
    print(f"Montante final: R$ {montante_final:.2f}")
    print(f"Juros acumulados: R$ {juros:.2f}")