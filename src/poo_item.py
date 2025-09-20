class Item:
    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self._descricao = descricao

    def obter_descricao(self):
        return self._descricao

    def __str__(self):
        return f"Título: {self.titulo} | Descrição: {self._descricao}"

    def apresentar(self):
        return f"{self.titulo}: {self._descricao}"