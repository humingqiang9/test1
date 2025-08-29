#!/usr/bin/env python3
"""
Script para renomear arquivos .txt adicionando um prefixo aleatório.
Salvo com nome aleatório: 2101aaf4c0.py
"""

import os
import random
import string


def gerar_prefixo_aleatorio(tamanho=6):
    """Gera um prefixo aleatório com letras e dígitos."""
    caracteres = string.ascii_lowercase + string.digits
    return ''.join(random.choice(caracteres) for _ in range(tamanho)) + "_"


def renomear_arquivos_txt(diretorio=".", prefixo=None):
    """
    Renomeia todos os arquivos .txt em um diretório adicionando um prefixo.
    
    Args:
        diretorio (str): Caminho para o diretório. Padrão é o diretório atual.
        prefixo (str, optional): Prefixo a ser adicionado. Se None, gera um aleatório.
    """
    # Gera prefixo aleatório se não foi fornecido
    if prefixo is None:
        prefixo = gerar_prefixo_aleatorio()
        print(f"Prefixo aleatório gerado: {prefixo}")
    
    # Verifica se o diretório existe
    if not os.path.exists(diretorio):
        print(f"Erro: O diretório '{diretorio}' não existe.")
        return
    
    if not os.path.isdir(diretorio):
        print(f"Erro: '{diretorio}' não é um diretório.")
        return
    
    # Contadores para o resumo
    contador_renomeados = 0
    contador_erros = 0
    
    # Processa cada arquivo no diretório
    for nome_arquivo in os.listdir(diretorio):
        # Verifica se é um arquivo .txt e se não possui o prefixo
        if nome_arquivo.endswith('.txt') and not nome_arquivo.startswith(prefixo):
            caminho_antigo = os.path.join(diretorio, nome_arquivo)
            novo_nome = prefixo + nome_arquivo
            caminho_novo = os.path.join(diretorio, novo_nome)
            
            # Verifica se o novo nome já existe
            if os.path.exists(caminho_novo):
                print(f"Aviso: '{novo_nome}' já existe. Pulando '{nome_arquivo}'.")
                continue
            
            # Tenta renomear o arquivo
            try:
                os.rename(caminho_antigo, caminho_novo)
                print(f"✓ '{nome_arquivo}' renomeado para '{novo_nome}'")
                contador_renomeados += 1
            except OSError as e:
                print(f"Erro ao renomear '{nome_arquivo}': {e}")
                contador_erros += 1
    
    # Exibe resumo da operação
    print(f"\nResumo:")
    print(f"  Arquivos renomeados: {contador_renomeados}")
    print(f"  Erros ocorridos: {contador_erros}")


if __name__ == "__main__":
    # Executa a função principal
    renomear_arquivos_txt()