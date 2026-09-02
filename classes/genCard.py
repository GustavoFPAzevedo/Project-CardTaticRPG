from pygame import Rect
class genericCard(Rect):
    """Base de todas as cartas.

    Atributos:
        hp (int): vida da carta
        x (int): posição x do canto superior esquerdo
        y (int): posição y do canto superior esquerdo
        l (int): largura 
        w (int): altura
    
    Métodos: 

    """
    def __init__(self, hp, x, y, l, w):
        super.__init__(self, x, y, l, w)
        self.hp = hp

    

