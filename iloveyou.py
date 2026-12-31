import math
import tkinter as tk

WIDTH, HEIGHT = 600, 560
BACKGROUND = "#1a0a12"
PINK = "#ff69b4"
LIGHT_PINK = "#ffc0cb"
STEPS = 120  # number of "I love you" words around the heart


def heart_point(t, scale):
    """Return the screen position of a point on the heart curve."""
    x = 16 * math.sin(t) ** 3
    y = (13 * math.cos(t) - 5 * math.cos(2 * t)
         - 2 * math.cos(3 * t) - math.cos(4 * t))
    return WIDTH / 2 + x * scale, HEIGHT / 2 - y * scale - 20


def animate(frame=0):
    canvas.delete("all")

    # Heartbeat effect, starting once the heart is fully drawn
    beat = 0
    if frame > STEPS:
        beat = abs(math.sin((frame - STEPS) * 0.12)) ** 6

    scale = 15 * (1 + 0.08 * beat)

    # Draw the heart one "I love you" at a time
    for i in range(min(frame, STEPS)):
        x, y = heart_point(2 * math.pi * i / STEPS, scale)
        canvas.create_text(x, y, text="I love you", fill=PINK,
                           font=("Arial", 9, "bold"))

    # Show the big message in the middle
    if frame > STEPS:
        size = int(30 + 8 * beat)
        canvas.create_text(WIDTH / 2, HEIGHT / 2 - 30, text="I Love You ❤",
                           fill=LIGHT_PINK, font=("Arial", size, "bold"))

    root.after(30, animate, frame + 1)


root = tk.Tk()
root.title("I Love You")
root.resizable(False, False)

# Place the window in the centre of the screen
left = (root.winfo_screenwidth() - WIDTH) // 2
top = (root.winfo_screenheight() - HEIGHT) // 2
root.geometry(f"{WIDTH}x{HEIGHT}+{left}+{top}")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BACKGROUND,
                   highlightthickness=0)
canvas.pack()

animate()
root.mainloop()