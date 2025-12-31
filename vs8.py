import pygame, sys, random, math

pygame.init()
pygame.mixer.init()

# ================= FONT =================
FONT_PATH = "assets/OpenSans-Regular.ttf"
font = pygame.font.Font(FONT_PATH, 14)     # 👈 nhỏ hơn
big_font = pygame.font.Font(FONT_PATH, 26)
title_font = pygame.font.Font(FONT_PATH, 34)

# ================= ÂM THANH =================
spin_sound = pygame.mixer.Sound("assets/spin.mp3")

# ================= SCREEN =================
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("VÒNG QUAY NOEL")

# ================= MÀU =================
WHITE=(255,255,255)
BLACK=(0,0,0)
RED=(220,60,60)
YELLOW=(255,220,0)
NOEL_BG=(20,30,70)

# ================= VÒNG QUAY =================
prizes = ["+10 điểm","+20 điểm","🍀 May mắn","🧠 Thông minh","👑 Siêu sao"]
colors = [
    (255,99,71),(255,215,0),(60,179,113),
    (100,149,237),(186,85,211)
]

wheel_center = (WIDTH//2, HEIGHT//2 + 20)
wheel_radius = 170
wheel_angle = 0
spin_speed = 0
spinning = False
spin_result = ""

snowflakes = [(random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(120)]

# ================= HÀM =================
def draw_text(text, x, y, color=WHITE, f=font, center=False):
    surf = f.render(text, True, color)
    rect = surf.get_rect()
    rect.center = (x, y) if center else (x, y)
    screen.blit(surf, rect)

def draw_noel_bg():
    screen.fill(NOEL_BG)
    for i,(x,y) in enumerate(snowflakes):
        pygame.draw.circle(screen, WHITE, (x,y), 2)
        snowflakes[i] = (x, (y+1) % HEIGHT)

def draw_wheel(center, radius, prizes, colors, angle):
    n = len(prizes)
    step = 2*math.pi/n

    for i in range(n):
        start = angle + i*step
        end = start + step

        points = [
            center,
            (center[0] + radius*math.cos(start), center[1] + radius*math.sin(start)),
            (center[0] + radius*math.cos(end),   center[1] + radius*math.sin(end))
        ]

        pygame.draw.polygon(screen, colors[i], points)
        pygame.draw.polygon(screen, BLACK, points, 2)

        # ===== TEXT (nhỏ + gần tâm) =====
        mid = start + step/2
        tx = center[0] + radius*0.38*math.cos(mid)
        ty = center[1] + radius*0.38*math.sin(mid)
        draw_text(prizes[i], tx, ty, BLACK, font, True)

    # ===== KIM NHỌN – ĐÂM VÀO VÒNG =====
    tip = (center[0], center[1] - radius + 8)
    pygame.draw.polygon(
        screen, RED,
        [
            tip,
            (center[0]-6, center[1]-radius-35),
            (center[0]+6, center[1]-radius-35)
        ]
    )

def get_prize_from_pointer(angle):
    """
    Kim luôn hướng lên (-90°).
    Lấy góc kim trừ góc quay để xác định ô trúng.
    """
    n = len(prizes)
    step = 2*math.pi/n

    pointer_angle = (-math.pi/2 - angle) % (2*math.pi)
    index = int(pointer_angle // step)
    return prizes[index]

# ================= LOOP =================
clock = pygame.time.Clock()

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if e.type == pygame.MOUSEBUTTONDOWN and not spinning:
            if spin_btn.collidepoint(e.pos):
                spinning = True
                spin_speed = random.uniform(0.4, 0.55)
                spin_result = ""
                spin_sound.play()

    draw_noel_bg()

    draw_text("🎄 VÒNG QUAY NOEL 🎄", WIDTH//2, 40, YELLOW, title_font, True)

    draw_wheel(wheel_center, wheel_radius, prizes, colors, wheel_angle)

    spin_btn = pygame.Rect(WIDTH//2-90, HEIGHT-90, 180, 45)
    pygame.draw.rect(screen, RED, spin_btn, border_radius=8)
    draw_text("QUAY NGAY", spin_btn.centerx, spin_btn.centery, WHITE, big_font, True)

    if spinning:
        wheel_angle += spin_speed
        spin_speed *= 0.985
        if spin_speed < 0.002:
            spinning = False
            spin_result = get_prize_from_pointer(wheel_angle)

    if spin_result:
        draw_text("🎁 Phần thưởng:", WIDTH//2, HEIGHT-150, WHITE, big_font, True)
        draw_text(spin_result, WIDTH//2, HEIGHT-115, YELLOW, big_font, True)

    pygame.display.update()
    clock.tick(60)
