import pygame, sys, random, math

pygame.init()
pygame.mixer.init()

# ================= FONT =================
FONT_PATH = "assets/OpenSans-Regular.ttf"
font = pygame.font.Font(FONT_PATH, 18) 
big_font = pygame.font.Font(FONT_PATH, 28)
title_font = pygame.font.Font(FONT_PATH, 34)

# ================= ÂM THANH =================
try:
    correct_sound = pygame.mixer.Sound("assets/correct.mp3")
    wrong_sound = pygame.mixer.Sound("assets/wrong.mp3")
except:
    correct_sound = wrong_sound = None

# ================= MAZE =================
TILE = 40
maze = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,0,1,0,0,0,1],
    [1,0,1,0,1,0,1,1,1,0,1,0,1,0,1],
    [1,0,1,0,0,0,0,1,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,1,0,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,1,1,1,1,0,1],
    [1,0,0,0,0,0,0,1,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]

ROWS, COLS = len(maze), len(maze[0])
WIDTH, HEIGHT = COLS * TILE, ROWS * TILE + 140
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("GAME MÊ CUNG CÂU HỎI")

# ================= MÀU =================
BLUE, BLACK, WHITE = (0,180,255), (0,0,0), (255,255,255)
DOT, YELLOW, GREEN = (170,0,200), (255,220,0), (0,200,120)
RED, GRAY = (220,60,60), (230,230,230)

# ================= CÂU HỎI =================
questions = [
    {"type":"text","q":"2 + 3 = ?","a":"5"},
    {"type":"mcq","q":"Thủ đô Việt Nam là gì?","options":["Huế","Hà Nội","Đà Nẵng","TP.HCM"],"a":"Hà Nội"},
    {"type":"text","q":"5 x 6 = ?","a":"30"},
    {"type":"mcq","q":"Số nguyên tố là?","options":["4","6","7","9"],"a":"7"},
    {"type":"text","q":"10 - 4 = ?","a":"6"},
    {"type":"mcq","q":"RAM dùng để làm gì?","options":["Lưu tạm","In ấn","Kết nối mạng","Lưu vĩnh viễn"],"a":"Lưu tạm"},
    {"type":"text","q":"8 : 2 = ?","a":"4"},
    {"type":"mcq","q":"Thiết bị nhập là?","options":["Chuột","Loa","Màn hình","Máy in"],"a":"Chuột"},
    {"type":"text","q":"9 + 1 = ?","a":"10"},
]
question_cells = [(7,1),(3,3),(11,1),(5,5),(9,3),(1,5),(11,5),(6,7),(3,1)]
answered = set()
player = [1,1]
show_question = False
user_input, current_q = "", None
option_rects = []

# Chỉ giữ lại Rect cho nút X của vòng quay
wheel_x_rect = pygame.Rect(WIDTH - 50, 10, 40, 40)

# ================= BIẾN VÒNG QUAY =================
prizes = ["IPHONE 15", "100K VND", "MẤT LƯỢT", "500K VND", "THÊM LƯỢT", "VOUCHER"]
wheel_angle = 0
is_spinning = False
spin_speed = 0
final_prize = None
spin_btn = pygame.Rect(WIDTH//2 - 50, HEIGHT - 55, 100, 40)

# ================= PHÁO HOA =================
particles = []
def create_firework(x, y):
    for _ in range(150):
        particles.append([[x, y], [random.uniform(-7, 7), random.uniform(-12, 3)], random.randint(3, 6), random.choice([RED, YELLOW, GREEN, BLUE, WHITE, (255, 105, 180)])])

# ================= HÀM HỖ TRỢ =================
def can_move(x,y): return 0<=x<COLS and 0<=y<ROWS and maze[y][x]!=1

def draw_text(text,x,y,color=WHITE,f=font,center=False):
    surf = f.render(text, True, color)
    rect = surf.get_rect(center=(x,y)) if center else surf.get_rect(topleft=(x,y))
    screen.blit(surf, rect)

def draw_rotated_text(text, center_wheel, radius, angle_deg, color, font):
    text_surf = font.render(text, True, color)
    rotated_surf = pygame.transform.rotate(text_surf, -angle_deg)
    rad = math.radians(angle_deg)
    dist = radius * 0.65 
    tx = center_wheel[0] + dist * math.cos(rad)
    ty = center_wheel[1] + dist * math.sin(rad)
    rect = rotated_surf.get_rect(center=(tx, ty))
    screen.blit(rotated_surf, rect)

def draw_text_box(text,x,y,w,color,font,center=False):
    words = text.split(" ")
    lines, cur = [], ""
    for w0 in words:
        if font.size(cur + w0)[0] <= w: cur += w0 + " "
        else: lines.append(cur); cur = w0 + " "
    lines.append(cur)
    for i, line in enumerate(lines):
        tx = x + w//2 if center else x
        ty = y + i * font.get_height()
        draw_text(line, tx, ty, color, font, center)

# ================= GAME LOOP =================
clock = pygame.time.Clock()

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()

        if not show_question and len(answered) < len(questions) and e.type == pygame.KEYDOWN:
            nx, ny = player
            if e.key == pygame.K_LEFT: nx -= 1
            elif e.key == pygame.K_RIGHT: nx += 1
            elif e.key == pygame.K_UP: ny -= 1
            elif e.key == pygame.K_DOWN: ny += 1
            if can_move(nx, ny): player = [nx, ny]

        if e.type == pygame.MOUSEBUTTONDOWN:
            # Thoát vòng quay khi nhấn nút X (Chỉ dành cho màn hình vòng quay)
            if len(answered) == len(questions) and wheel_x_rect.collidepoint(e.pos):
                answered.clear()
                final_prize = None

            # Nút Quay
            if len(answered) == len(questions) and spin_btn.collidepoint(e.pos) and not is_spinning:
                is_spinning = True
                spin_speed = random.randint(25, 40)
                final_prize = None

            # Chọn đáp án MCQ
            if show_question and questions[current_q]["type"] == "mcq":
                for i, r in enumerate(option_rects):
                    if r.collidepoint(e.pos):
                        opt = questions[current_q]["options"][i]
                        if correct_sound: (correct_sound if opt == questions[current_q]["a"] else wrong_sound).play()
                        if opt == questions[current_q]["a"]: answered.add(question_cells[current_q])
                        show_question = False

        if show_question and questions[current_q]["type"] == "text" and e.type == pygame.KEYDOWN:
            if e.key == pygame.K_RETURN:
                if correct_sound: (correct_sound if user_input == questions[current_q]["a"] else wrong_sound).play()
                if user_input == questions[current_q]["a"]: answered.add(question_cells[current_q])
                show_question = False; user_input = ""
            elif e.key == pygame.K_BACKSPACE: user_input = user_input[:-1]
            else: user_input += e.unicode

    screen.fill(BLACK)
    for y in range(ROWS):
        for x in range(COLS):
            if maze[y][x] == 1: pygame.draw.rect(screen, BLUE, (x*TILE, y*TILE, TILE, TILE))
            else: pygame.draw.circle(screen, DOT, (x*TILE+20, y*TILE+20), 3)

    for pos in question_cells:
        if pos not in answered: pygame.draw.circle(screen, YELLOW, (pos[0]*TILE+20, pos[1]*TILE+20), 8)
    pygame.draw.circle(screen, GREEN, (player[0]*TILE+20, player[1]*TILE+20), 12)
    draw_text("GAME MÊ CUNG CÂU HỎI", WIDTH//2, HEIGHT-110, YELLOW, title_font, True)

    if tuple(player) in question_cells and tuple(player) not in answered and not show_question:
        current_q = question_cells.index(tuple(player)); show_question = True

    # HIỂN THỊ POPUP CÂU HỎI (ĐÃ BỎ NÚT X)
    if show_question:
        popup = pygame.Rect(0, 0, WIDTH-80, 340)
        popup.center = (WIDTH//2, (ROWS*TILE)//2)
        pygame.draw.rect(screen, GRAY, popup); pygame.draw.rect(screen, BLACK, popup, 2)
        draw_text_box(questions[current_q]["q"], popup.x+20, popup.y+40, popup.width-40, BLACK, big_font, True)
        
        # PHẦN VẼ NÚT X CŨ Ở ĐÂY ĐÃ ĐƯỢC XÓA BỎ
        
        ans_y = popup.y + 110
        if questions[current_q]["type"] == "text":
            r = pygame.Rect(popup.centerx-100, ans_y+40, 200, 42)
            pygame.draw.rect(screen, BLACK, r, 2); draw_text(user_input, r.x+10, r.centery, BLACK, font, False)
        else:
            option_rects = []
            for i, opt in enumerate(questions[current_q]["options"]):
                r = pygame.Rect(popup.centerx-100, ans_y + i*50, 200, 42); option_rects.append(r)
                pygame.draw.rect(screen, BLACK, r, 2); draw_text(opt, r.centerx, r.centery, BLACK, font, True)

    # VÒNG QUAY THƯỞNG (GIỮ NÚT X ĐỂ THOÁT KHI XONG)
    if len(answered) == len(questions):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 220)); screen.blit(overlay, (0, 0))
        
        # Vẽ nút X vòng quay
        pygame.draw.rect(screen, RED, wheel_x_rect)
        draw_text("X", wheel_x_rect.centerx, wheel_x_rect.centery, WHITE, big_font, True)
        
        center = (WIDTH//2, (ROWS*TILE)//2 + 20)
        radius = 135
        
        if is_spinning:
            wheel_angle += spin_speed
            spin_speed *= 0.985
            if spin_speed < 0.2:
                is_spinning = False; spin_speed = 0
                idx = int(((wheel_angle % 360) // (360/len(prizes))))
                final_prize = prizes[len(prizes) - 1 - idx]
                for _ in range(6): 
                    create_firework(random.randint(50, WIDTH-50), random.randint(50, HEIGHT-200))

        for i in range(len(prizes)):
            start_a = wheel_angle + i * (360/len(prizes))
            end_a = wheel_angle + (i+1) * (360/len(prizes))
            pts = [center]
            for a in range(int(start_a), int(end_a)+2):
                pts.append((center[0] + radius * math.cos(math.radians(a)), center[1] + radius * math.sin(math.radians(a))))
            color_list = [(255,87,34), (76,175,80), (33,150,243), (255,193,7), (156,39,176), (0,188,212)]
            pygame.draw.polygon(screen, color_list[i % len(color_list)], pts)
            pygame.draw.polygon(screen, BLACK, pts, 2)
            mid_a = start_a + (180/len(prizes))
            draw_rotated_text(prizes[i], center, radius, mid_a, WHITE, font)

        pygame.draw.polygon(screen, YELLOW, [(center[0]+radius-10, center[1]), (center[0]+radius+25, center[1]-15), (center[0]+radius+25, center[1]+15)])
        pygame.draw.rect(screen, GREEN if not is_spinning else GRAY, spin_btn, border_radius=10)
        draw_text("QUAY", spin_btn.centerx, spin_btn.centery, BLACK, font, True)

        if final_prize:
            draw_text(f"CHÚC MỪNG: {final_prize}", WIDTH//2, center[1] + radius + 55, YELLOW, big_font, True)

        for p in particles[:]:
            p[0][0] += p[1][0]; p[0][1] += p[1][1]; p[1][1] += 0.25; p[2] -= 0.12 
            if p[2] > 0: pygame.draw.circle(screen, p[3], (int(p[0][0]), int(p[0][1])), int(p[2]))
            else: particles.remove(p)

    pygame.display.update()
    clock.tick(60)