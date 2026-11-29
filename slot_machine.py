
import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Slot Machine 🎰")

clock = pygame.time.Clock()

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

mascot_images = [
    pygame.image.load(os.path.join(BASE_DIR, "mascot", filename))
    for filename in [
        "idle1.png",
        "idle2.png",
        "spin1.png",
        "spin2.png",
        "win.png",
        "big.png",
        "jackpot.png"
    ]
]

for i in range(len(mascot_images)):
    if i != 6:
        mascot_images[i] = pygame.transform.scale(mascot_images[i], (300, 300))

mascot_state = "idle"
mood = "happy"
last_spin_was_win = False
spin_count = 0

# Images
names = ["cherry", "lucky", "lemon", "grape", "diamond", "coin", "7", "bell"]

symbols = [
    pygame.image.load(os.path.join(BASE_DIR, "slot_symbols", name + ".png"))
    for name in names
]
SYMBOL_SIZE = 90
symbols = [pygame.transform.scale(img, (SYMBOL_SIZE, SYMBOL_SIZE)) for img in symbols]

weighted_symbols = (
    [symbols[0]] * 5 +
    [symbols[2]] * 5 +
    [symbols[3]] * 5 +
    [symbols[7]] * 4 +
    [symbols[1]] * 4 +
    [symbols[5]] * 4 +
    [symbols[4]] * 3 +
    [symbols[6]] * 2
)

def make_strip():
    return [random.choice(weighted_symbols) for _ in range(40)]

reels = [make_strip(), make_strip(), make_strip()]
positions = [0, 0, 0]
velocities = [0, 0, 0]

spinning = False
stop_times = [0, 0, 0]

# máquina
machine_w, machine_h = 440, 340
machine_x = (WIDTH - machine_w) // 2
machine_y = (HEIGHT - machine_h) // 2

corner_radius = 30

window_w = SYMBOL_SIZE * 3 + 80
window_h = SYMBOL_SIZE * 3
window_x = machine_x + (machine_w - window_w) // 2
window_y = machine_y + (machine_h - window_h) // 2
window_rect = pygame.Rect(window_x, window_y, window_w, window_h)

column_gap = 20

# palanca
pivot = (machine_x + machine_w + 30, machine_y + machine_h - 120)
lever_length = 120
lever_angle = 0
pulling = False

particles = []
message = ""

font = pygame.font.SysFont(None, 55)
big_font = pygame.font.SysFont(None, 110)

# logica
def start_spin():
    global spinning, stop_times, velocities, message, mascot_state

    spinning = True
    message = ""

    if mood == "happy":
        mascot_state = "spin"
    else:
        mascot_state = "spin"

    now = pygame.time.get_ticks()
    stop_times = [now + 1200, now + 1600, now + 2000]
    velocities[:] = [40, 40, 40]

def get_symbol(reel, pos, row):
    return reel[int(pos // SYMBOL_SIZE + row) % len(reel)]

def check_win():
    global message, mascot_state, mood, spin_count

    s1 = get_symbol(reels[0], positions[0], 1)
    s2 = get_symbol(reels[1], positions[1], 1)
    s3 = get_symbol(reels[2], positions[2], 1)

    if s1 == s2 == s3:
        # ganar → reset ciclo
        spin_count = 0
        mood = "happy"

        if s1 == symbols[6]:
            message = "JACKPOT"
            mascot_state = "jackpot"
            spawn_particles(900, "jackpot")

        elif s1 == symbols[4]:
            message = "BIG WIN"
            mascot_state = "big"
            spawn_particles(500, "big")

        else:
            message = "WIN"
            mascot_state = "win"
            spawn_particles(250, "win")

    else:
        spin_count += 1

        # después de 3 tiros → pasa a sad
        if spin_count >= 3:
            mood = "sad"

        mascot_state = "idle"

# yay
class Particle:
    def __init__(self, x, y, mode="win"):
        self.x = x
        self.y = y
        self.mode = mode

        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(2, 12)

        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed

        if mode == "jackpot":
            self.vy -= random.uniform(6, 12)
            self.color = random.choice([(255,215,0),(255,255,255),(0,255,255),(255,0,255)])
        elif mode == "big":
            self.color = random.choice([(255,80,0),(255,0,255),(255,255,0)])
        else:
            self.color = (255,215,0)

        self.life = random.randint(50, 140)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.15
        self.life -= 1

    def draw(self):
        # efecto fuego artificial
        pygame.draw.line(screen, self.color, (self.x, self.y), (self.x - self.vx * 2, self.y - self.vy * 2), 2)
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 3)

def spawn_particles(amount, mode):
    for _ in range(amount):

        if mode == "jackpot":
            px = random.randint(0, WIDTH)
            py = HEIGHT   # suben desde abajo
        else:
            px = random.randint(machine_x, machine_x + machine_w)
            py = random.randint(machine_y, machine_y + machine_h)

        particles.append(Particle(px, py, mode))

# luces
def draw_lights(rect, radius):
    spacing = 20
    t = pygame.time.get_ticks() // 150
    points = []

    for x in range(rect.left + radius, rect.right - radius, spacing):
        points.append((x, rect.top))
    for y in range(rect.top + radius, rect.bottom - radius, spacing):
        points.append((rect.right, y))
    for x in range(rect.right - radius, rect.left + radius, -spacing):
        points.append((x, rect.bottom))
    for y in range(rect.bottom - radius, rect.top + radius, -spacing):
        points.append((rect.left, y))

    def arc(cx, cy, r, a1, a2):
        pts = []
        for i in range(4):
            t = i / 3
            a = a1 + t * (a2 - a1)
            pts.append((cx + math.cos(a)*r, cy + math.sin(a)*r))
        return pts

    points += arc(rect.left+radius, rect.top+radius, radius, math.pi, 1.5*math.pi)
    points += arc(rect.right-radius, rect.top+radius, radius, 1.5*math.pi, 2*math.pi)
    points += arc(rect.right-radius, rect.bottom-radius, radius, 0, 0.5*math.pi)
    points += arc(rect.left+radius, rect.bottom-radius, radius, 0.5*math.pi, math.pi)

    for i,(x,y) in enumerate(points):
        color = (255,220,0) if (i+t)%3==0 else (120,80,0)
        pygame.draw.circle(screen, color, (int(x),int(y)), 5)

# loop
running = True
anim_tick = 0
anim_frame = 0

while running:
    screen.fill((18,18,30))

    anim_tick += 1
    if anim_tick % 30 == 0:
        anim_frame = 1 - anim_frame

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and not spinning:
            pulling = True

        if event.type == pygame.MOUSEBUTTONUP:
            if pulling:
                pulling = False
                start_spin()

    # palanca
    if pulling:
        lever_angle = min(60, lever_angle + 5)
    else:
        lever_angle *= 0.85

    now = pygame.time.get_ticks()

    for i in range(3):
        if spinning:
            if now < stop_times[i]:
                positions[i] += velocities[i]
            else:
                velocities[i] *= 0.94
                positions[i] += velocities[i]

                if velocities[i] < 0.5:
                    velocities[i] = 0
                    positions[i] = round(positions[i]/SYMBOL_SIZE)*SYMBOL_SIZE

        positions[i] %= len(reels[i])*SYMBOL_SIZE

    if spinning and all(v==0 for v in velocities):
        spinning = False
        check_win()

    # frame
    frame_rect = pygame.Rect(machine_x,machine_y,machine_w,machine_h)
    pygame.draw.rect(screen,(120,20,20),frame_rect,border_radius=30)
    pygame.draw.rect(screen,(220,180,60),frame_rect,6,border_radius=30)

    draw_lights(frame_rect.inflate(10,10),35)

    # reels
    total_width = SYMBOL_SIZE*3 + column_gap*2
    start_x = window_rect.centerx - total_width//2

    for i in range(3):
        x = start_x + i*(SYMBOL_SIZE+column_gap)
        for j in range(-2,6):
            idx = (int(positions[i]//SYMBOL_SIZE)+j)%len(reels[i])
            y = window_rect.y + j*SYMBOL_SIZE - (positions[i]%SYMBOL_SIZE)
            screen.set_clip(window_rect)
            screen.blit(reels[i][idx],(x,y))
            screen.set_clip(None)

    pygame.draw.rect(screen,(220,180,60),window_rect,3,border_radius=10)
   
    # control de mascota
    MASCOT_X = 5
    MASCOT_Y = HEIGHT - 300   # más arriba o abajo
    MASCOT_SIZE = (300, 400)

    jackpot_size = (840, 1250)
    jackpot_x = (WIDTH - jackpot_size[0]) // 2
    jackpot_y = (HEIGHT - jackpot_size[1]) // 2
   
    if mascot_state == "jackpot":
        pass
    
    else:
        if mascot_state == "idle":
            img = mascot_images[0] if mood == "happy" else mascot_images[1]
    
        elif mascot_state == "spin":
            img = mascot_images[2] if mood == "happy" else mascot_images[3]
    
        elif mascot_state == "win":
            img = mascot_images[4]
    
        elif mascot_state == "big":
            img = mascot_images[5]
    
        else:
            img = mascot_images[0]
    
        img_scaled = pygame.transform.scale(img, (MASCOT_SIZE))
        screen.blit(img_scaled, (MASCOT_X, MASCOT_Y))
        
    # palanca
    ex = pivot[0] + math.sin(math.radians(lever_angle))*120
    ey = pivot[1] - math.cos(math.radians(lever_angle))*120

    pygame.draw.line(screen,(200,200,200),pivot,(ex,ey),10)
    pygame.draw.circle(screen,(255,0,0),(int(ex),int(ey)),14)

    if message:
        txt = big_font.render(message,True,(255,215,0))
        screen.blit(txt,(WIDTH//2 - txt.get_width()//2,machine_y-80))

    for p in particles[:]:
        p.update()
        p.draw()
        if p.life <= 0:
            particles.remove(p)

    # JACKPOT encima de TODO
    if mascot_state == "jackpot":
        jackpot_img = pygame.transform.scale(mascot_images[6], jackpot_size)
        screen.blit(jackpot_img, (jackpot_x, jackpot_y))
        img = None

    pygame.display.flip()
    clock.tick(60)

pygame.quit()