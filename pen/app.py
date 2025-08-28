import tkinter as tk
from point import Point
from line import Line
from pen import Pen
from canvas import TKpanel

class App:
    def _init_(self):
        self.root = tk.Tk()
        self.root.title("Fatima's Canvas")
        self.canvas = TKpanel(self.root, width=400, height=400)
        self.canvas.pack()

    def run(self):
        print("Welcome to OOP demonstration using Point class\n") 

        P = Point()
        P.x = 2
        P.y = 4
        Q = Point(7, 3)
        R = P + Q

        print("Point R = P + Q:", R)
        print("X value of R:", R.x)
        print("Y value of R:", R.y)

        pen = Pen(self.canvas)
        pen.move_to(100 , 100)
        pen.line_to(200, 100)   
        pen.line_to(200, 200)   
        pen.line_to(100, 200)   
        pen.line_to(100, 100)
        
        print("\nProgram completed successfully.")
        self.root.mainloop()


if __name__ == "_main_":
    App().run()
