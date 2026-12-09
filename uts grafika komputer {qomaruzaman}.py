
import tkinter as tk
import math

# ==========================================
# UTS GRAFIKA KOMPUTER
# DANAU SENJA DAN PERAHU
# ==========================================

WIDTH = 1000
HEIGHT = 600
FPS = 30
INTERVAL = 33  # Waktu jeda animasi dalam milidetik

root = tk.Tk()
root.title("Danau Senja dan Perahu")
root.resizable(False, False)

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    highlightthickness=0
)
canvas.pack()

frame = 0
speed = 1.0
paused = False

boat_x = -100
cloud_x = 50
wind_angle = 0
sun_scale = 1.0
scale_direction = 0.01


# ==========================================
# ALGORITMA GARIS DDA
# ==========================================

def dda(x1, y1, x2, y2, color, width=1):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))

    if steps == 0:
        return

    x_inc = dx / steps
    y_inc = dy / steps

    x, y = x1, y1
    points = []

    for i in range(steps + 1):
        points.extend((round(x), round(y)))
        x += x_inc
        y += y_inc

    canvas.create_line(
        *points,
        fill=color,
        width=width
    )


# ==========================================
# ALGORITMA MIDPOINT CIRCLE
# ==========================================

def midpoint_circle(cx, cy, radius, color):
    x = 0
    y = int(radius)
    p = 1 - y

    points = set()

    while x <= y:
        points.update([
            (cx+x, cy+y), (cx-x, cy+y),
            (cx+x, cy-y), (cx-x, cy-y),
            (cx+y, cy+x), (cx-y, cy+x),
            (cx+y, cy-x), (cx-y, cy-x)
        ])

        x += 1

        if p < 0:
            p += 2*x + 1
        else:
            y -= 1
            p += 2*(x-y) + 1

    for px, py in points:
        canvas.create_rectangle(
            px, py, px+1, py+1,
            fill=color,
            outline=color
        )


# ==========================================
# TRANSFORMASI GEOMETRI 2D
# ==========================================

def transform(points, tx=0, ty=0,
              angle=0, scale=1,
              reflect=False):

    rad = math.radians(angle)
    result = []

    for x, y in points:
        # Scaling
        x *= scale
        y *= scale

        # Refleksi terhadap sumbu X
        if reflect:
            y = -y

        # Rotasi
        rx = x * math.cos(rad) - y * math.sin(rad)
        ry = x * math.sin(rad) + y * math.cos(rad)

        # Translasi
        result.append((tx + rx, ty + ry))

    return result


def polygon(points, color, outline=None):
    flat = [v for point in points for v in point]

    canvas.create_polygon(
        *flat,
        fill=color,
        outline=outline or color
    )


# ==========================================
# LANGIT DAN MATAHARI
# ==========================================

def draw_sky():
    colors = [
        "#49345E",
        "#795477",
        "#B66B77",
        "#E99A70",
        "#F7C58A"
    ]

    for i, color in enumerate(colors):
        canvas.create_rectangle(
            0, i*85, WIDTH, (i+1)*85,
            fill=color,
            outline=color
        )

    radius = int(55 * sun_scale)

    midpoint_circle(
        790, 180, radius,
        "#FFE5A0"
    )


# ==========================================
# AWAN BERGERAK
# ==========================================

def draw_cloud(x, y):
    for dx, dy, r in [
        (0, 10, 20),
        (25, 0, 28),
        (55, 10, 22)
    ]:
        canvas.create_oval(
            x+dx-r, y+dy-r,
            x+dx+r, y+dy+r,
            fill="#F7D6C8",
            outline=""
        )


# ==========================================
# GUNUNG
# ==========================================

def draw_mountains():
    polygon([
        (0, 390), (170, 180),
        (340, 390)
    ], "#66546F")

    polygon([
        (220, 390), (470, 145),
        (720, 390)
    ], "#554A69")

    polygon([
        (620, 390), (850, 210),
        (1100, 390)
    ], "#70536C")

    polygon([
        (420, 195), (470, 145),
        (520, 195), (485, 182),
        (470, 190), (450, 175)
    ], "#F5D9C4")


# ==========================================
# POHON
# ==========================================

def draw_tree(x, y, scale=1):
    canvas.create_rectangle(
        x-6*scale, y,
        x+6*scale, y+45*scale,
        fill="#513B35",
        outline=""
    )

    for offset in [0, 25, 50]:
        polygon([
            (x, y-80*scale+offset*scale),
            (x-30*scale, y-25*scale+offset*scale),
            (x+30*scale, y-25*scale+offset*scale)
        ], "#264F46")


def draw_trees():
    draw_tree(70, 400, 1.2)
    draw_tree(150, 430, 0.9)
    draw_tree(900, 420, 1.1)
    draw_tree(960, 440, 0.8)


# ==========================================
# KINCIR ANGIN DENGAN ROTASI
# ==========================================

def draw_windmill():
    cx = 300
    cy = 335

    canvas.create_rectangle(
        294, 335, 306, 460,
        fill="#D8B78C",
        outline=""
    )

    for angle in [0, 90, 180, 270]:
        points = transform(
            [(0, 0), (-9, -75), (9, -75)],
            tx=cx,
            ty=cy,
            angle=wind_angle + angle
        )

        polygon(points, "#F5E6CE", "#8A6B58")

    midpoint_circle(cx, cy, 9, "#754B40")


# ==========================================
# DANAU DAN REFLEKSI CAHAYA
# ==========================================

def draw_lake():
    canvas.create_rectangle(
        0, 420, WIDTH, HEIGHT,
        fill="#315E76",
        outline=""
    )

    for i in range(15):
        y = 445 + i*9
        panjang = 40 + (i % 4)*30

        dda(
            790-panjang, y,
            790+panjang, y,
            "#D99B82", 2
        )

    # Gelombang danau
    for i in range(25):
        x = (i*47 + frame*2) % WIDTH
        y = 480 + (i*17) % 110

        dda(x, y, x+25, y, "#83B5C1", 2)


# ==========================================
# PERAHU DAN BAYANGAN REFLEKSI
# ==========================================

def draw_boat(x, y):
    # Refleksi perahu
    reflection = transform(
        [(-55, 0), (55, 0), (38, 25), (-40, 25)],
        tx=x,
        ty=y,
        reflect=True
    )

    reflection = [
        (px, 2*y - py)
        for px, py in reflection
    ]

    polygon(reflection, "#648D9B")

    # Badan perahu
    polygon([
        (x-60, y),
        (x+60, y),
        (x+38, y+25),
        (x-40, y+25)
    ], "#8A493D", "#59362F")

    # Tiang
    dda(x, y, x, y-90, "#E9D4B5", 4)

    # Layar kiri
    polygon([
        (x-5, y-85),
        (x-5, y-10),
        (x-48, y-10)
    ], "#F7E6C8")

    # Layar kanan
    polygon([
        (x+5, y-80),
        (x+5, y-12),
        (x+42, y-12)
    ], "#E9B98F")


# ==========================================
# RUMPUT
# ==========================================

def draw_grass():
    for i in range(70):
        x = (i*53) % WIDTH
        y = 425 + (i*13) % 80

        dda(x, y, x-5, y-12, "#8BAA78", 2)
        dda(x, y, x+5, y-15, "#A7C18C", 2)


# ==========================================
# LOOP ANIMASI
# ==========================================

def animate():
    global frame, boat_x, cloud_x
    global wind_angle, sun_scale
    global scale_direction

    canvas.delete("all")

    # Z-ORDER / URUTAN LAPISAN
    draw_sky()
    draw_cloud(cloud_x, 110)
    draw_cloud(cloud_x+350, 210)
    draw_mountains()
    draw_windmill()
    draw_trees()
    draw_lake()
    draw_grass()

    # Perahu
    draw_boat(boat_x, 500)

    # Judul
    canvas.create_text(
        500, 35,
        text="DANAU SENJA DAN PERAHU",
        font=("Arial", 23, "bold"),
        fill="white"
    )

    canvas.create_text(
        65, 25,
        text=f"FPS: {FPS}",
        font=("Arial", 12, "bold"),
        fill="white"
    )

    if paused:
        canvas.create_text(
            500, 75,
            text="ANIMASI DIJEDA",
            font=("Arial", 14, "bold"),
            fill="white"
        )

    if not paused:
        # Translasi perahu
        boat_x += 2 * speed

        if boat_x > WIDTH + 100:
            boat_x = -100

        # Translasi awan
        cloud_x += speed

        if cloud_x > WIDTH + 100:
            cloud_x = -120

        # Rotasi kincir
        wind_angle = (wind_angle + 5 * speed) % 360

        # Scaling matahari
        sun_scale += scale_direction

        if sun_scale > 1.15:
            scale_direction = -0.01

        if sun_scale < 0.85:
            scale_direction = 0.01

        frame += 1

    # Mengulang animasi setiap 33 milidetik
    root.after(INTERVAL, animate)


# ==========================================
# KONTROL KEYBOARD
# ==========================================

def toggle_pause(event=None):
    global paused
    paused = not paused


def faster(event=None):
    global speed
    speed = min(3, speed + 0.25)


def slower(event=None):
    global speed
    speed = max(0.25, speed - 0.25)


def reset(event=None):
    global frame, boat_x, cloud_x
    global wind_angle, sun_scale, speed
    global scale_direction, paused

    frame = 0
    boat_x = -100
    cloud_x = 50
    wind_angle = 0
    sun_scale = 1.0
    speed = 1.0
    scale_direction = 0.01
    paused = False


# ==========================================
# PENGATURAN TOMBOL
# ==========================================

root.bind("<space>", toggle_pause)
root.bind("<Up>", faster)
root.bind("<Down>", slower)
root.bind("r", reset)
root.bind("R", reset)
root.bind("<Escape>", lambda event: root.destroy())


# ==========================================
# MENJALANKAN PROGRAM
# ==========================================

animate()
root.mainloop()
