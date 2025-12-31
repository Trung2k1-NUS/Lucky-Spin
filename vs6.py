import pygame, sys, random

pygame.init()
pygame.mixer.init()

# ================= FONT =================
FONT_PATH = "assets/OpenSans-Regular.ttf"
font = pygame.font.Font(FONT_PATH, 22)
big_font = pygame.font.Font(FONT_PATH, 28)
title_font = pygame.font.Font(FONT_PATH, 34)

# ================= ÂM THANH =================
correct_sound = pygame.mixer.Sound("assets/correct.mp3")
wrong_sound   = pygame.mixer.Sound("assets/wrong.mp3")
spin_sound    = pygame.mixer.Sound("assets/spin.mp3")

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

ROWS = len(maze)
COLS = len(maze[0])
WIDTH = COLS * TILE
HEIGHT = ROWS * TILE + 140
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("GAME MÊ CUNG CÂU HỎI")

# ================= MÀU =================
BLUE=(0,180,255)
BLACK=(0,0,0)
DOT=(170,0,200)
WHITE=(255,255,255)
YELLOW=(255,220,0)
GREEN=(0,200,120)
RED=(220,60,60)
GRAY=(230,230,230)

# ================= CÂU HỎI =================
questions = [
 {"type":"text","q":"2 + 3 = ?","a":"5"},
 {"type":"mcq","q":"Thủ đô Việt Nam là gì?",
  "options":["Huế","Hà Nội","Đà Nẵng","TP.HCM"],"a":"Hà Nội"},
 {"type":"text","q":"5 x 6 = ?","a":"30"},
 {"type":"mcq","q":"Số nguyên tố là?",
  "options":["4","6","7","9"],"a":"7"},
 {"type":"text","q":"10 - 4 = ?","a":"6"},
 {"type":"mcq","q":"RAM dùng để làm gì?",
  "options":["Lưu tạm","In ấn","Kết nối mạng","Lưu vĩnh viễn"],"a":"Lưu tạm"},
 {"type":"text","q":"8 : 2 = ?","a":"4"},
 {"type":"mcq","q":"Thiết bị nhập là?",
  "options":["Chuột","Loa","Màn hình","Máy in"],"a":"Chuột"},
 {"type":"text","q":"9 + 1 = ?","a":"10"},
]

# ================= VỊ TRÍ CÂU HỎI (ĐÃ SỬA LỖI) =================
question_cells = [
    (7,1),(3,3),(11,1),(5,5),(9,3),
    (1,5),(11,5),(6,7),(3,1)  # ✔ (7,7) → (6,7)
]

answered = set()
player = [1,1]
show_question = False
show_spin = False
user_input = ""
current_q = None

# ================= NÚT ĐÓNG =================
close_btn = pygame.Rect(WIDTH-120, 100, 40, 40)

# ================= VÒNG QUAY =================
prizes = ["+10 điểm","🎉 +20 điểm","🧠 Thông minh","🍀 May mắn","👑 Siêu sao"]
spin_result = ""

# ================= HÀM =================
def draw_text(t,x,y,c=WHITE,f=font):
    screen.blit(f.render(t,True,c),(x,y))

def can_move(x,y):
    return maze[y][x] != 1

# ================= GAME LOOP =================
clock = pygame.time.Clock()

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # ===== DI CHUYỂN =====
        if not show_question and not show_spin and e.type == pygame.KEYDOWN:
            nx, ny = player
            if e.key == pygame.K_LEFT:  nx -= 1
            if e.key == pygame.K_RIGHT: nx += 1
            if e.key == pygame.K_UP:    ny -= 1
            if e.key == pygame.K_DOWN:  ny += 1
            if can_move(nx, ny):
                player = [nx, ny]

        # ===== CÂU HỎI =====
        if show_question:
            q = questions[current_q]

            if e.type == pygame.MOUSEBUTTONDOWN:
                if close_btn.collidepoint(e.pos):
                    show_question = False
                    user_input = ""

            if q["type"]=="text" and e.type==pygame.KEYDOWN:
                if e.key==pygame.K_RETURN:
                    if user_input==q["a"]:
                        correct_sound.play()
                        answered.add(question_cells[current_q])
                    else:
                        wrong_sound.play()
                    show_question=False
                    user_input=""
                elif e.key==pygame.K_BACKSPACE:
                    user_input=user_input[:-1]
                else:
                    user_input+=e.unicode

            if q["type"]=="mcq" and e.type==pygame.MOUSEBUTTONDOWN:
                for i,opt in enumerate(q["options"]):
                    r = pygame.Rect(120,230+i*45,400,35)
                    if r.collidepoint(e.pos):
                        if opt==q["a"]:
                            correct_sound.play()
                            answered.add(question_cells[current_q])
                        else:
                            wrong_sound.play()
                        show_question=False

        # ===== VÒNG QUAY =====
        if show_spin and e.type == pygame.MOUSEBUTTONDOWN:
            if spin_btn.collidepoint(e.pos):
                spin_sound.play()
                spin_result = random.choice(prizes)

    # ================= VẼ =================
    screen.fill(BLACK)

    for y in range(ROWS):
        for x in range(COLS):
            if maze[y][x]==1:
                pygame.draw.rect(screen,BLUE,(x*TILE,y*TILE,TILE,TILE))
            else:
                pygame.draw.circle(screen,DOT,(x*TILE+20,y*TILE+20),3)

    for pos in question_cells:
        if pos not in answered:
            pygame.draw.circle(screen,YELLOW,(pos[0]*TILE+20,pos[1]*TILE+20),8)

    pygame.draw.circle(screen,GREEN,(player[0]*TILE+20,player[1]*TILE+20),12)

    draw_text("GAME MÊ CUNG CÂU HỎI",20,HEIGHT-130,YELLOW,title_font)
    draw_text(f"Đã trả lời: {len(answered)}/9",20,HEIGHT-80)

    if tuple(player) in question_cells and tuple(player) not in answered and not show_spin:
        current_q = question_cells.index(tuple(player))
        show_question = True

    if show_question:
        pygame.draw.rect(screen,GRAY,(60,90,WIDTH-120,320))
        pygame.draw.rect(screen,BLACK,(60,90,WIDTH-120,320),2)
        draw_text(questions[current_q]["q"],80,120,BLACK,big_font)

        pygame.draw.rect(screen,RED,close_btn)
        draw_text("X",close_btn.x+12,close_btn.y+5,WHITE,big_font)

        if questions[current_q]["type"]=="text":
            pygame.draw.rect(screen,BLACK,(80,200,300,40),2)
            draw_text(user_input,90,210,BLACK)
        else:
            for i,opt in enumerate(questions[current_q]["options"]):
                r = pygame.Rect(120,230+i*45,400,35)
                pygame.draw.rect(screen,BLACK,r,2)
                draw_text(opt,130,235+i*45,BLACK)

    if len(answered) >= 9:
        show_spin = True
        pygame.draw.rect(screen,GRAY,(200,150,300,200))
        spin_btn = pygame.Rect(250,260,200,40)
        pygame.draw.rect(screen,RED,spin_btn)
        draw_text("🎡 QUAY THƯỞNG",265,268,WHITE)
        draw_text(spin_result,260,230,YELLOW)

    pygame.display.update()
    clock.tick(60)
