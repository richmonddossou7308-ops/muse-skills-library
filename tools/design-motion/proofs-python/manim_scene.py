from manim import *

config.pixel_width = 1280
config.pixel_height = 720
config.frame_rate = 30
config.background_color = "#0B1026"

class MotionProof(Scene):
    def construct(self):
        title = Text("MOTION DESIGN", font_size=72, weight=BOLD,
                     gradient=(BLUE, TEAL, GREEN))
        sub = Text("Manim Community - Python - 720p", font_size=32, color=WHITE)
        sub.next_to(title, DOWN, buff=0.4)
        circle = Circle(radius=1.1, color=YELLOW, stroke_width=8)
        circle.move_to(LEFT * 4.2 + DOWN * 1.6)
        square = Square(side_length=1.8, color=PINK, stroke_width=8)
        square.move_to(RIGHT * 4.2 + DOWN * 1.6)
        star = Star(n=5, outer_radius=1.0, color=ORANGE, fill_opacity=0.85)
        star.move_to(DOWN * 1.6)
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP), run_time=0.6)
        self.play(Create(circle), Create(square), GrowFromCenter(star), run_time=1.0)
        self.play(Rotate(square, angle=PI/2), circle.animate.scale(1.25),
                  Rotate(star, angle=2*PI), run_time=1.0)
        self.play(title.animate.scale(1.08), run_time=0.5)
        self.wait(0.5)
