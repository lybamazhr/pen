import tkinter as tk
from line import Line
from point import Point

class TKpanel(tk.Canvas):
    def __init__(self, master=None, width=400, height=400, **kwargs):
        super().__init__(master, width=width, height=height, bg="white", **kwargs)
        self.lines = []

    def add_line(self, p1: Point, p2: Point):
        self.lines.append(Line(p1, p2))
        print(f"Line from ({p1.x}, {p1.y}) to ({p2.x}, {p2.y})")
        self.draw()

    def draw(self):
        self.delete("all")
        for line in self.lines:
            self.create_line(line.start.x, line.start.y, line.end.x, line.end.y, fill="black", width=2)