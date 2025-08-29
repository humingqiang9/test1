import random
import string

def calcular_juros_simples(capital, taxa, tempo):
    """
    Calcula o juros simples dado o capital, taxa e tempo.
    
    Formula: J = C * i * t
    
    Onde:
    J = Juros
    C = Capital
    i = Taxa (em decimal)
    t = Tempo
    
    Args:
        capital (float): O valor do capital inicial
        taxa (float): A taxa de juros (em porcentagem, será convertida para decimal)
        tempo (float): O período de tempo
        
    Returns:
        float: O valor dos juros calculados
    """
    # Converter taxa de porcentagem para decimal
    taxa_decimal = taxa / 100
    
    # Calcular juros simples
    juros = capital * taxa_decimal * tempo
    
    return juros

def gerar_nome_arquivo_aleatorio(prefixo="juros_simples", extensao=".py"):
    """
    Gera um nome de arquivo aleatório com letras e números.
    
    Args:
        prefixo (str): Prefixo para o nome do arquivo
        extensao (str): Extensão do arquivo
        
    Returns:
        str: Nome de arquivo aleatório
    """
    # Gerar 8 caracteres aleatórios
    caracteres_aleatorios = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    
    # Combinar prefixo, caracteres aleatórios e extensão
    nome_arquivo = f"{prefixo}_{caracteres_aleatorios}{extensao}"
    
    return nome_arquivo

# Exemplo de uso
if __name__ == "__main__":
    # Parâmetros de exemplo
    capital_inicial = 1000.0  # R$ 1000,00
    taxa_juros = 5.0         # 5% ao mês
    periodo_tempo = 12       # 12 meses
    
    # Calcular juros
    juros_calculados = calcular_juros_simples(capital_inicial, taxa_juros, periodo_tempo)
    
    # Mostrar resultado
    montante_final = capital_inicial + juros_calculados
    print(f"Capital inicial: R$ {capital_inicial:.2f}")
    print(f"Taxa de juros: {taxa_juros}%")
    print(f"Período: {periodo_tempo} meses")
    print(f"Juros simples calculados: R$ {juros_calculados:.2f}")
    print(f"Montante final: R$ {montante_final:.2f}")
    
    # Gerar nome de arquivo aleatório
    nome_arquivo = gerar_nome_arquivo_aleatorio()
    print(f"Arquivo salvo como: {nome_arquivo}")