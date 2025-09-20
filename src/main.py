#!/usr/bin/env python3
from poo_tarefas import Tarefa


def main():
    tarefa1 = Tarefa("Estudar Python",
    'aprender conceitos básicos de python', "2023-10-01")
    tarefa2 = Tarefa("Fazer compras", 'Ir ao mercado com a lista de compras da semana',"2023-10-02")
    tarefa3 = Tarefa("Estudar POO","Revisar Aula 05 sobre classes e objetos.","2025-10-20")

    print(tarefa1)
    print(tarefa2)
    print(tarefa3)

    tarefa1.concluir()
    print(tarefa1)

    print(tarefa2.obter_descricao())
    print(tarefa1.apresentar())


if __name__ == "__main__":
    main()