#!/usr/bin/env python3
"""
Script para renomear arquivos .txt adicionando um prefixo aleatório.
Nome do script gerado aleatoriamente: 52b9d1cb0b12.py
"""

import os
import secrets
import string
from pathlib import Path


def gerar_prefixo_aleatorio(tamanho=8):
    """Gera um prefixo aleatório seguro usando o módulo secrets."""
    caracteres = string.ascii_lowercase + string.digits
    return ''.join(secrets.choice(caracteres) for _ in range(tamanho)) + "_"


def renomear_arquivos_txt_com_prefixo(diretorio=".", prefixo=None):
    """
    Renomeia todos os arquivos .txt em um diretório adicionando um prefixo.
    
    Args:
        diretorio (str): Caminho para o diretório. Padrão é o diretório atual.
        prefixo (str, optional): Prefixo a ser adicionado. Se None, gera um aleatório.
    """
    # Converte o caminho para um objeto Path
    caminho_diretorio = Path(diretorio)
    
    # Verifica se o diretório existe
    if not caminho_diretorio.exists():
        print(f"Erro: O diretório '{diretorio}' não existe.")
        return
    
    if not caminho_diretorio.is_dir():
        print(f"Erro: '{diretorio}' não é um diretório.")
        return
    
    # Gera um prefixo aleatório se nenhum foi fornecido
    if prefixo is None:
        prefixo = gerar_prefixo_aleatorio()
        print(f"Prefixo aleatório gerado: {prefixo}")
    
    # Contadores para estatísticas
    total_renomeados = 0
    total_erros = 0
    
    # Processa cada item no diretório
    for item in caminho_diretorio.iterdir():
        # Verifica se é um arquivo .txt e se ainda não possui o prefixo
        if item.is_file() and item.name.endswith('.txt') and not item.name.startswith(prefixo):
            novo_nome = prefixo + item.name
            novo_caminho = caminho_diretorio / novo_nome
            
            # Verifica se o novo arquivo já existe
            if novo_caminho.exists():
                print(f"Aviso: O arquivo '{novo_nome}' já existe. Pulando '{item.name}'.")
                continue
            
            # Tenta renomear o arquivo
            try:
                item.rename(novo_caminho)
                print(f"✓ Renomeado '{item.name}' para '{novo_nome}'")
                total_renomeados += 1
            except OSError as e:
                print(f"Erro ao renomear '{item.name}': {e}")
                total_erros += 1
    
    # Exibe o resumo da operação
    print(f"\nResumo da operação:")
    print(f"  Arquivos renomeados: {total_renomeados}")
    print(f"  Erros encontrados: {total_erros}")


if __name__ == "__main__":
    # Executa a função principal no diretório atual
    renomear_arquivos_txt_com_prefixo()