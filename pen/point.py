class Point:
    count = 0
    def __init__(self, x=0.0, y=0.0):
        if isinstance(x, Point):
            self._x = x._x
            self._y = x._y
        else:
            self._x = float(x)
            self._y = float(y)
            Point.count +=1

    @property
    def x(self):
        return self._x
    @x.setter
    def x(self, value):
        self._x = float(value)

    @property
    def y(self):
        return self._y
    @y.setter
    def y(self,value):
        self._y = float(value)

    def add(self, other):
        if not isinstance(other, Point):
            raise TypeError("can only add point to point")
        return Point(self._x + other._x, self._y + other._y) 

    def __add__(self, other):
        return self.add(other)

    def __str__(self):
        return f"Point({self._x}, {self._y})"
    def __repr__(self):
        return f"Point({self._x}, {self._y})"

    def __eq__(self,other):
        return  isinstance(other,Point) and self._x == other._x and self._y == other._y

    def distance(self, p):
        return ((self._x - p._x) ** 2 + (self._y - p._y) ** 2) ** 0.5

    @classmethod
    def get_instance_count(cls):
        return cls.count   

                   