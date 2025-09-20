from poo_item import Item
class Tarefa(Item):
    def __init__(self, titulo, descricao, data_conclusao):
        super().__init__(titulo, descricao)
        self.data_conclusao = data_conclusao
        self.concluida = False

    def concluir(self):
        self.concluida = True

    def __str__(self):
        status = "Concluída" if self.concluida else "Pendente"
        return f"Título: {self.titulo} | Descrição: {self._descricao} | Data de conclusão: {self.data_conclusao} | Status: {status}"

    def obter_descricao(self):
        return self._descricao

    def apresentar(self):
        apresentacao = super().apresentar()
        status = "Concluída" if self.concluida else "Pendente"
        return f"{apresentacao} com o Status atual de {status}"
