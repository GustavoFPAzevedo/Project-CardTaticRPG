from genCard import genericCard

class summonCard(genericCard):
    """Invocação
    Atributos:
    hp (int): vida da carta
    x (int): posição x do canto superior esquerdo
    y (int): posição y do canto superior esquerdo
    l (int): largura 
    w (int): altura
    Métodos:
    """
    def __init__(self, hp, x, y, l, w, atk, mov):
        super().__init__(hp, x, y, l, w)
        self.mov = mov