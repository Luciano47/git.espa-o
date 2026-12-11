#!/usr/bin/env python3
"""Guia de comandos Git: buscar por palavra e listar por categoria."""
import sys

COMANDOS = [
    # (comando, categoria, descricao)
    ("git init", "inicio", "Cria um repositório novo na pasta atual"),
    ("git clone URL", "inicio", "Baixa uma cópia de um repositório da internet"),
    ("git status", "dia a dia", "Mostra o que mudou e o que falta salvar"),
    ("git add .", "dia a dia", "Prepara todos os arquivos alterados para o commit"),
    ("git commit -m \"mensagem\"", "dia a dia", "Salva uma foto do projeto com uma mensagem"),
    ("git push", "internet", "Envia seus commits para o GitHub"),
    ("git pull", "internet", "Baixa as novidades do GitHub para o seu computador"),
    ("git log --oneline", "historico", "Lista os commits, um por linha"),
    ("git diff", "historico", "Mostra o que mudou e ainda não foi salvo"),
    ("git branch", "branches", "Lista as branches (ramificações) do projeto"),
    ("git checkout -b nome", "branches", "Cria uma branch nova e entra nela"),
    ("git merge nome", "branches", "Junta uma branch na branch atual"),
    ("git restore arquivo", "desfazer", "Descarta as mudanças de um arquivo"),
    ("git reset --soft HEAD~1", "desfazer", "Desfaz o último commit mantendo os arquivos"),
]


def buscar(termo):
    termo = termo.lower()
    return [c for c in COMANDOS if termo in c[0].lower() or termo in c[2].lower()]


def categorias():
    return sorted({c[1] for c in COMANDOS})


def por_categoria(categoria):
    return [c for c in COMANDOS if c[1] == categoria]


def mostrar(lista):
    for comando, categoria, descricao in lista:
        print(f"  {comando:<32} [{categoria}] {descricao}")


def demo():
    print("=== Guia de comandos Git ===")
    print("Categorias:", ", ".join(categorias()))
    for cat in categorias():
        print(f"\n-- {cat} --")
        mostrar(por_categoria(cat))
    print("\nBusca por 'commit':")
    mostrar(buscar("commit"))


def teste():
    assert len(COMANDOS) >= 10
    assert "inicio" in categorias() and "internet" in categorias()
    assert any("push" in c[0] for c in buscar("github"))
    assert buscar("xyz-inexistente") == []
    assert all(c[1] == "branches" for c in por_categoria("branches"))
    assert len(por_categoria("branches")) == 3
    print("OK - todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    elif len(sys.argv) > 1:
        mostrar(buscar(" ".join(sys.argv[1:])))
    else:
        demo()
