import matplotlib.pyplot as plt


class ChartDrawer:
    def __init__(self, points):
        self.__points = []
        for x, y in points:
            self.add_point(x, y)

    @property
    def points(self):
        # Возвращаем копию, не раскрывая внутренний список.
        return [point.copy() for point in self.__points]

    def add_point(self, x, y):
        self.__points.append([x, y])

    def remove_point(self, x, y):
        count = len(self.__points)
        self.__points = [point for point in self.__points
                         if point != [x, y]]
        return count - len(self.__points)

    def draw(self):
        if self.__points:
            x, y = zip(*self.__points)
            plt.plot(x, y, marker="o")
        plt.title("ChartDrawer")
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.grid(True)
        plt.show()


if __name__ == "__main__":
    chart = ChartDrawer([[1, 2], [2, 4], [3, 3]])
    print("Исходные точки:", chart.points)
    chart.add_point(4, 5)
    chart.remove_point(2, 4)
    print("Изменённые точки:", chart.points)
    chart.draw()
