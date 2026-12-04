import turtle

class Planet:
    def __init__(self, name, radius, mass, distance, x, y, vel_x, vel_y, color:str):
        self._name = name
        self._radius = radius
        self.__mass = mass
        self._distance = distance
        self._x = x
        self._y = y
        self._vel_x = vel_x
        self._vel_y = vel_y
        self.__t = turtle.Turtle()
        self.__t.color(color)
        self.__t.shape("circle")
        self.__t.penup()
        self.__t.goto(self._x, self._y)
        self.__t.pendown()

    def get_mass(self):
        return self.__mass

    def get_distance(self):
        return self._distance

    def get_x_pos(self):
        return self._x

    def get_x_vel(self):
        return self._vel_x

    def get_y_pos(self):
        return self._y

    def get_y_vel(self):
        return self._vel_y

    def set_x_vel(self, new_x_vel):
        self._vel_x = new_x_vel

    def set_y_vel(self, new_y_vel):
        self._vel_y = new_y_vel

    def move_to(self, new_x, new_y):
        self._x = new_x
        self._y = new_y
        self.__t.goto(self._x, self._y)

    def __str__(self):
        return f"Planet(name={self._name}, mass={self.__mass}, x={self._x}, y={self._y})"

    def __eq__(self, other):
        return self._name == other._name

def main():
    p1 = Planet("Earth", 5.0, 100.0, 1000.0, 1.0, 1.0, 500.0, 100.0, "Blue")
    p2 = Planet("Earth", 5.0, 100.0, 1000.0, 1.0, 1.0, 500.0, 100.0, "Blue")
    planets = [p1]
    print(p2 in planets)

if __name__ == "__main__":
    main()