#!/usr/bin/env python3
"""
Script para renomear arquivos .txt adicionando um prefixo aleatório.
Nome do script gerado aleatoriamente: bHWqNhFT9gA.py
"""

import os
import secrets
import string
from pathlib import Path


def gerar_prefixo_seguro(tamanho=7):
    """Gera um prefixo seguro e aleatório usando secrets."""
    caracteres = string.ascii_lowercase + string.digits
    return ''.join(secrets.choice(caracteres) for _ in range(tamanho)) + "_"


def renomear_txt_com_prefixo(diretorio_alvo=".", prefixo_customizado=None):
    """
    Renomeia todos os arquivos .txt em um diretório adicionando um prefixo.
    
    Args:
        diretorio_alvo (str): Caminho para o diretório. Padrão é o diretório atual.
        prefixo_customizado (str, optional): Prefixo específico. Se None, gera um aleatório.
    """
    # Gera prefixo aleatório se não foi fornecido
    if prefixo_customizado is None:
        prefixo = gerar_prefixo_seguro()
        print(f"Prefixo seguro gerado: {prefixo}")
    else:
        prefixo = prefixo_customizado
        # Garante que o prefixo termine com underscore
        if not prefixo.endswith('_'):
            prefixo += '_'
    
    # Converte para Path para melhor manipulação
    caminho = Path(diretorio_alvo)
    
    # Verifica se o diretório existe
    if not caminho.exists():
        print(f"Erro: O diretório '{diretorio_alvo}' não existe.")
        return
    
    if not caminho.is_dir():
        print(f"Erro: '{diretorio_alvo}' não é um diretório.")
        return
    
    # Contadores para estatísticas
    arquivos_renomeados = 0
    erros_ocorridos = 0
    
    # Processa cada arquivo .txt no diretório
    for arquivo in caminho.iterdir():
        # Verifica se é um arquivo .txt e se não possui o prefixo
        if arquivo.is_file() and arquivo.name.endswith('.txt') and not arquivo.name.startswith(prefixo):
            novo_nome = prefixo + arquivo.name
            novo_caminho = caminho / novo_nome
            
            # Verifica se o novo nome já existe
            if novo_caminho.exists():
                print(f"Aviso: '{novo_nome}' já existe. Pulando '{arquivo.name}'.")
                continue
            
            # Tenta renomear o arquivo
            try:
                arquivo.rename(novo_caminho)
                print(f"✓ Renomeado: '{arquivo.name}' → '{novo_nome}'")
                arquivos_renomeados += 1
            except OSError as e:
                print(f"Erro ao renomear '{arquivo.name}': {e}")
                erros_ocorridos += 1
    
    # Exibe resumo final
    print(f"\nEstatísticas finais:")
    print(f"  • Arquivos renomeados: {arquivos_renomeados}")
    print(f"  • Erros registrados: {erros_ocorridos}")


if __name__ == "__main__":
    # Executa a função principal no diretório atual
    renomear_txt_com_prefixo()