from manim import *

class SimpleVector(Scene):
    def construct(self):
        self.camera.background_color = WHITE

        text = Text("My First Manim Code", color=BLACK)
        self.play(Write(text))
        self.wait(2)
