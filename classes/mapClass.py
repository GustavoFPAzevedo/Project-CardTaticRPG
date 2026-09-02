class map():
    """Mapa do jogo
    Atributos:
        map (matriz): uma matriz de valores int
            0 indica terreno normal
            1 indica obstáculo
            2 indica terreno difícil
            Ex: [0, 0, 1]
                [0, 0, 0]
                [0, 0, 0]
    Métodos:
    """
    def __init__(self, map):
        self.map = map
