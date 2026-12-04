from solar_system import SolarSystem
import turtle
from sun import Sun
from planet import Planet


class Simulation:
    def __init__(self, solar_system, width, height, num_periods):
        self._solar_system = solar_system
        self._width = width
        self._height = height
        self._num_periods = num_periods
        self.__t = turtle.Turtle()
        self.__t.hideturtle()
        self.__screen = turtle.Screen()
        self.__screen.setup(width = self._width, height = self._height)
        self.__screen.bgcolor("black")
        self.__t.clear()

    def run(self):
        self._solar_system.show_planets()
        for a_move in range(self._num_periods):
            self._solar_system.move_planets()
            self._solar_system.show_planets()

    def freeze(self):
        self.__screen.exitonclick()

if __name__ == "__main__":
    solar_system = SolarSystem()
    simulation = Simulation(solar_system, 500, 500, 2000)

    sol = Sun("SOL", 5000, 1000000000000000, 5800, 0, 0)

    solar_system.add_sun(sol)

    earth = Planet("EARTH", 50.0, 100, 75, 0, 75, 20.0, 0.0, "blue")
    solar_system.add_planet(earth)

    mars = Planet("MARS", 40.5, .1, 62, 10.0, 125.0, 40, 20, "red")
    solar_system.add_planet(mars)

    simulation.run()