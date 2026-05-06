from modelos.cardapio.item_cardapio import ItemCardapio

class Prato(ItemCardapio): #Herança sendo aplcada na classe Prato
    def __init__ (self, nome, preco, descricao):
        super().__init__(nome, preco) #usamos super() para herdar atributos da classe "pai"
        self.descricao = descricao 

    def __str__(self):
        return f'{self._nome}'