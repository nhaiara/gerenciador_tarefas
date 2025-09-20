#!/usr/bin/env python3
from poo_tarefas import Tarefa
from poo_gerenciador_tarefas import GerenciadorTarefas


def main():
        gerenciador = GerenciadorTarefas()
        tarefa1 = Tarefa("Estudar Python", "aprender conceitos básicos de python", "2023-10-01")
        tarefa2 = Tarefa("Fazer compras", "Ir ao mercado com a lista de compras da semana", "2023-10-02")
        tarefa3 = Tarefa("Estudar POO", "Revisar Aula 05 sobre classes e objetos.", "2025-10-20")

        gerenciador.adicionar_tarefa(tarefa1)
        gerenciador.adicionar_tarefa(tarefa2)
        gerenciador.adicionar_tarefa(tarefa3)

        print("Tarefas:")
        for t in gerenciador.listar_tarefas():
            print(t)

        gerenciador.remover_tarefa("Fazer compras")
        print("\nApós remover 'Fazer compras':")
        for t in gerenciador.listar_tarefas():
            print(t)


if __name__ == "__main__":
    main()