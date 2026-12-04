import turtle

class Sun:
    def __init__(self, name, radius, mass, temp, x, y):
        self._name = name
        self._radius = radius
        self._mass = mass
        self._temp = temp
        self._x = x
        self._y = y
        self.__t = turtle.Turtle()
        self.__t.color("yellow")
        self.__t.shape("circle")
        self.__t.goto(self._x, self._y)

    def get_mass(self):
        return self._mass

    def get_x_pos(self):
        return self._x

    def get_y_pos(self):
        return self._y

    def __str__(self):
        return f"Sun(name={self.__name}, mass={self.__mass}, y={self.__y}, temp={self.__temp})"