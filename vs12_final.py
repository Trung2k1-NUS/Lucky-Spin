import pygame, sys, random, math

pygame.init()
pygame.mixer.init()

# ================= CẤU HÌNH NHẠC & ÂM THANH =================
try:
    pygame.mixer.music.load("assets/background_music.mp3")
    pygame.mixer.music.set_volume(0.2)
    pygame.mixer.music.play(-1)
    
    # Thêm hiệu ứng âm thanh
    snd_correct = pygame.mixer.Sound("assets/correct.mp3") # File khi trả lời đúng
    snd_wrong = pygame.mixer.Sound("assets/wrong.mp3")     # File khi trả lời sai
except:
    print("Lưu ý: Kiểm tra lại thư mục assets cho file mp3/wav.")
    snd_correct = None
    snd_wrong = None

# ================= CẤU HÌNH & FONT =================
FONT_PATH = "assets/OpenSans-Regular.ttf"
try:
    font = pygame.font.Font(FONT_PATH, 16) 
    big_font = pygame.font.Font(FONT_PATH, 26)
    title_font = pygame.font.Font(FONT_PATH, 32)
except:
    font = pygame.font.SysFont("Arial", 16)
    big_font = pygame.font.SysFont("Arial", 26)
    title_font = pygame.font.SysFont("Arial", 32, bold=True)

SCI_BLUE, SCI_DARK = (41, 128, 185), (44, 62, 80)
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
YELLOW, GREEN, RED, GRAY = (255, 220, 0), (46, 204, 113), (231, 76, 60), (220, 220, 220)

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
pygame.display.set_caption("CHINH PHỤC KHOA HỌC TỰ NHIÊN")

# ================= TẢI ẢNH NHÂN VẬT =================
try:
    player_img = pygame.image.load("assets/player.png").convert_alpha()
    player_img = pygame.transform.scale(player_img, (36, 36))
except:
    player_img = pygame.Surface((36, 36))
    player_img.fill(GREEN)

questions = [
    {"type":"mcq","q":"[TOÁN] Số Pi (π) xấp xỉ bằng bao nhiêu?","options":["3.14","2.14","4.14","5.14"],"a":"3.14"},
    {"type":"text","q":"[HÓA] Ký hiệu hóa học của nguyên tố Vàng là gì?","a":"Au"},
    {"type":"mcq","q":"[SINH] Cơ quan nào lọc máu trong cơ thể người?","options":["Tim","Phổi","Thận","Dạ dày"],"a":"Thận"},
    {"type":"mcq","q":"[TIN] 1 Byte bằng bao nhiêu Bit?","options":["4 Bit","8 Bit","16 Bit","32 Bit"],"a":"8 Bit"},
    {"type":"text","q":"[LÝ] Đơn vị đo lực là gì?","a":"Newton"},
    {"type":"mcq","q":"[HÓA] Khí nào chiếm tỉ lệ cao nhất trong không khí?","options":["Oxy","Nitơ","CO2","Hydro"],"a":"Nitơ"},
    {"type":"text","q":"[TOÁN] Căn bậc hai của 144 là?","a":"12"},
    {"type":"mcq","q":"[SINH] Hiện tượng quang hợp xảy ra ở bộ phận nào?","options":["Rễ","Thân","Lá","Hoa"],"a":"Lá"},
    {"type":"text","q":"[TIN] Viết tắt của bộ vi xử lý trung tâm là?","a":"CPU"},
]
question_cells = [(7,1),(3,3),(11,1),(5,5),(9,3),(1,5),(11,5),(6,7),(3,1)]
answered = set()
player = [1,1]
show_question = False
user_input, current_q = "", None
option_rects = []

question_x_rect = pygame.Rect(0,0,30,30) 
wheel_x_rect = pygame.Rect(WIDTH - 45, 10, 35, 35)

prizes = ["KÍNH HIỂN VI", "100K VND", "MẤT LƯỢT", "MÁY TÍNH", "THÊM LƯỢT", "VOUCHER"]
wheel_angle = 0
is_spinning = False
spin_speed = 0
final_prize = None
spin_btn = pygame.Rect(WIDTH//2 - 50, HEIGHT - 55, 100, 40)
particles = []

def create_firework(x, y):
    for _ in range(100):
        particles.append([[x, y], [random.uniform(-5, 5), random.uniform(-10, 2)], random.randint(2, 4), random.choice([RED, YELLOW, GREEN, SCI_BLUE, WHITE])])

def can_move(x,y): return 0<=x<COLS and 0<=y<ROWS and maze[y][x]!=1

def draw_text(text,x,y,color=WHITE,f=font,center=False):
    surf = f.render(text, True, color)
    rect = surf.get_rect(center=(x,y)) if center else surf.get_rect(topleft=(x,y))
    screen.blit(surf, rect)

def draw_rotated_text(text, center_wheel, radius, angle_deg, color, font):
    text_surf = font.render(text, True, color)
    rad = math.radians(angle_deg)
    dist = radius * 0.55 
    tx = center_wheel[0] + dist * math.cos(rad)
    ty = center_wheel[1] + dist * math.sin(rad)
    rotated_surf = pygame.transform.rotate(text_surf, -angle_deg)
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
    popup_rect = pygame.Rect(0, 0, WIDTH-80, 340)
    popup_rect.center = (WIDTH//2, (ROWS*TILE)//2)
    question_x_rect.topright = (popup_rect.right - 5, popup_rect.y + 5)

    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()

        if e.type == pygame.MOUSEBUTTONDOWN:
            if show_question and question_x_rect.collidepoint(e.pos):
                show_question = False
                user_input = ""
                player = [1,1] 
                continue

            if len(answered) == len(questions) and wheel_x_rect.collidepoint(e.pos):
                answered.clear()
                final_prize = None
                player = [1, 1] 
                continue

            if len(answered) == len(questions) and spin_btn.collidepoint(e.pos) and not is_spinning:
                is_spinning = True; spin_speed = random.randint(25, 40); final_prize = None

            if show_question and questions[current_q]["type"] == "mcq":
                for i, r in enumerate(option_rects):
                    if r.collidepoint(e.pos):
                        if questions[current_q]["options"][i] == questions[current_q]["a"]:
                            answered.add(question_cells[current_q])
                            if snd_correct: snd_correct.play()
                        else:
                            if snd_wrong: snd_wrong.play()
                        show_question = False

        if not show_question and e.type == pygame.KEYDOWN:
            nx, ny = player
            if e.key == pygame.K_LEFT: nx -= 1
            elif e.key == pygame.K_RIGHT: nx += 1
            elif e.key == pygame.K_UP: ny -= 1
            elif e.key == pygame.K_DOWN: ny += 1
            if can_move(nx, ny): player = [nx, ny]

        if show_question and questions[current_q]["type"] == "text" and e.type == pygame.KEYDOWN:
            if e.key == pygame.K_RETURN:
                if user_input.strip().lower() == questions[current_q]["a"].lower():
                    answered.add(question_cells[current_q])
                    if snd_correct: snd_correct.play()
                else:
                    if snd_wrong: snd_wrong.play()
                show_question = False; user_input = ""
            elif e.key == pygame.K_BACKSPACE: user_input = user_input[:-1]
            else: user_input += e.unicode

    # --- VẼ MÀN HÌNH ---
    screen.fill(BLACK)
    for y in range(ROWS):
        for x in range(COLS):
            if maze[y][x] == 1:
                pygame.draw.rect(screen, SCI_DARK, (x*TILE, y*TILE, TILE, TILE))
                pygame.draw.rect(screen, SCI_BLUE, (x*TILE, y*TILE, TILE, TILE), 1)
            else:
                pygame.draw.circle(screen, (40,40,40), (x*TILE+20, y*TILE+20), 2)

    for pos in question_cells:
        if pos not in answered: pygame.draw.circle(screen, YELLOW, (pos[0]*TILE+20, pos[1]*TILE+20), 8)
    
    screen.blit(player_img, (player[0]*TILE + (TILE-36)//2, player[1]*TILE + (TILE-36)//2))
    draw_text("CHINH PHỤC KHOA HỌC", WIDTH//2, HEIGHT-110, YELLOW, title_font, True)

    if tuple(player) in question_cells and tuple(player) not in answered and not show_question:
        current_q = question_cells.index(tuple(player)); show_question = True

    if show_question:
        pygame.draw.rect(screen, GRAY, popup_rect, border_radius=10)
        pygame.draw.rect(screen, SCI_DARK, popup_rect, 3, border_radius=10)
        pygame.draw.rect(screen, RED, question_x_rect, border_radius=3)
        draw_text("x", question_x_rect.centerx, question_x_rect.centery - 2, WHITE, font, True)
        draw_text_box(questions[current_q]["q"], popup_rect.x+20, popup_rect.y+40, popup_rect.width-40, BLACK, big_font, True)
        
        ans_y = popup_rect.y + 110
        if questions[current_q]["type"] == "text":
            # --- CẢI TIẾN: CĂN GIỮA Ô NHẬP LIỆU ---
            r = pygame.Rect(popup_rect.centerx-100, ans_y+50, 200, 42)
            pygame.draw.rect(screen, WHITE, r, border_radius=5)
            pygame.draw.rect(screen, BLACK, r, 2, border_radius=5)
            # Dùng r.centerx và center=True để chữ luôn ở giữa
            draw_text(user_input, r.centerx, r.centery, BLACK, big_font, center=True)
        else:
            option_rects = []
            for i, opt in enumerate(questions[current_q]["options"]):
                r = pygame.Rect(popup_rect.centerx-110, ans_y + i*50, 220, 42); option_rects.append(r)
                pygame.draw.rect(screen, WHITE, r, border_radius=5)
                pygame.draw.rect(screen, SCI_BLUE, r, 2, border_radius=5)
                draw_text(opt, r.centerx, r.centery, BLACK, font, True)

    if len(answered) == len(questions):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 220)); screen.blit(overlay, (0, 0))
        pygame.draw.rect(screen, RED, wheel_x_rect, border_radius=5)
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
                for _ in range(6): create_firework(random.randint(50, WIDTH-50), 200)

        for i in range(len(prizes)):
            start_a = wheel_angle + i * (360/len(prizes))
            end_a = wheel_angle + (i+1) * (360/len(prizes))
            pts = [center]
            for a in range(int(start_a), int(end_a)+2):
                pts.append((center[0] + radius * math.cos(math.radians(a)), center[1] + radius * math.sin(math.radians(a))))
            
            color_list = [SCI_BLUE, GREEN, RED, YELLOW, (155, 89, 182), (52, 152, 219)]
            pygame.draw.polygon(screen, color_list[i % len(color_list)], pts)
            pygame.draw.polygon(screen, WHITE, pts, 2)
            mid_a = start_a + (180/len(prizes))
            draw_rotated_text(prizes[i], center, radius, mid_a, WHITE, font)

        pygame.draw.polygon(screen, YELLOW, [(center[0]+radius-10, center[1]), (center[0]+radius+25, center[1]-15), (center[0]+radius+25, center[1]+15)])
        pygame.draw.rect(screen, GREEN if not is_spinning else GRAY, spin_btn, border_radius=10)
        draw_text("QUAY", spin_btn.centerx, spin_btn.centery, WHITE, font, True)

        if final_prize:
            # Sửa lại vị trí Y từ HEIGHT-60 lên HEIGHT-85 để không bị đè lên nút "QUAY"
            draw_text(f"CHÚC MỪNG: {final_prize}", WIDTH//2, HEIGHT-85, YELLOW, big_font, True)

        for p in particles[:]:
            p[0][0] += p[1][0]; p[0][1] += p[1][1]; p[1][1] += 0.2; p[2] -= 0.1 
            if p[2] > 0: pygame.draw.circle(screen, p[3], (int(p[0][0]), int(p[0][1])), int(p[2]))
            else: particles.remove(p)

    pygame.display.update()
    clock.tick(60)