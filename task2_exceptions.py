class ImpossibleValue(ValueError):
    def __init__(self, a, b):
        self.a = a
        self.b = b
        super().__init__( f"Прямоугольник со сторонами {self.a}, {self.b} не может существовать" )