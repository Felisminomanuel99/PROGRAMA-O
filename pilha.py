class Pilha:
    def __init__(self):
        self.__pilha = []

    def inserir(self, item):
        self.__pilha.append(item)

    def remover(self):
        return self.__pilha.pop() if self.__pilha else None

        return self.__pilha[-1] if self.__pilha else None

    def pesquisar(self, item):
        return item in self.__pilha

    def vazia(self):
        return len(self.__pilha) == 0

    def tamanho(self):
        return len(self.__pilha)

    def __str__(self):
        return str(self.__pilha)


print(" ===================== Felismino Manuel =====================: ")
pilha_estudantes = Pilha()

pilha_estudantes.inserir("estudante 1")
pilha_estudantes.inserir("estudante 2")
pilha_estudantes.inserir("estudante 3")
pilha_estudantes.inserir("estudante 4")

print(f"Pilha atual: {pilha_estudantes}: ")
print(f"Tamanho da pilha: {pilha_estudantes.tamanho()} elementos: ")
ultimo = pilha_estudantes.remover()
print(f"Último atendido (saiu): {ultimo}: ")
print(f"Pilha final: {pilha_estudantes}: ")
