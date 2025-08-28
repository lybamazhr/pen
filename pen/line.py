from point import Point

class Line:
    def _init_(self , start:Point , end:Point):
        if not isinstance(start,Point) or not isinstance(end,Point):
            raise TypeError("start and end must be point instance")
        self.start= start
        self.end = end

    def length(self):
        return self.start.distance(self.end)

    def _str_(self):
        return f"({self.start},{self.end})"