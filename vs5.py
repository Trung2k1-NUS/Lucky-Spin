import pygame, sys

pygame.init()
pygame.mixer.init()

# ================= FONT =================
FONT_PATH = "assets/OpenSans-Regular.ttf"
font = pygame.font.Font(FONT_PATH, 22)
big_font = pygame.font.Font(FONT_PATH, 28)
title_font = pygame.font.Font(FONT_PATH, 34)

# ================= ÂM THANH =================
correct_sound = pygame.mixer.Sound("assets/correct.mp3")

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
BLUE = (0,180,255)
BLACK = (0,0,0)
DOT = (170,0,200)
WHITE = (255,255,255)
YELLOW = (255,220,0)
GREEN = (0,200,120)
RED = (220,60,60)
GRAY = (230,230,230)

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
 {"type":"mcq","q":"Python là gì?",
  "options":["Trò chơi","Ngôn ngữ","Virus","Trang web"],"a":"Ngôn ngữ"},
]

# ================= VỊ TRÍ CÂU HỎI (ĐÃ LỌC HỢP LỆ) =================
raw_cells = [(7,1),(3,3),(11,1),(5,5),(9,3),
             (1,5),(13,5),(7,7),(3,1),(11,7)]

question_cells = [
    pos for pos in raw_cells
    if 0 <= pos[0] < COLS and 0 <= pos[1] < ROWS and maze[pos[1]][pos[0]] != 1
]

answered = set()
current_q = None

# ================= PLAYER =================
player = [1,1]
show_question = False
user_input = ""

close_btn = pygame.Rect(0,0,0,0)

# ================= HÀM =================
def draw_text(text, x, y, color=WHITE, f=font):
    screen.blit(f.render(text, True, color), (x, y))

def can_move(x,y):
    return maze[y][x] != 1

# ================= GAME LOOP =================
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if not show_question and event.type == pygame.KEYDOWN:
            nx, ny = player
            if event.key == pygame.K_LEFT: nx -= 1
            if event.key == pygame.K_RIGHT: nx += 1
            if event.key == pygame.K_UP: ny -= 1
            if event.key == pygame.K_DOWN: ny += 1
            if can_move(nx, ny):
                player = [nx, ny]

        if show_question:
            q = questions[current_q]

            if event.type == pygame.MOUSEBUTTONDOWN:
                if close_btn.collidepoint(event.pos):
                    show_question = False
                    user_input = ""

            if q["type"] == "text" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if user_input == q["a"]:
                        answered.add(question_cells[current_q])
                        correct_sound.play()
                    show_question = False
                    user_input = ""
                elif event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                else:
                    user_input += event.unicode

            if q["type"] == "mcq" and event.type == pygame.MOUSEBUTTONDOWN:
                for i,opt in enumerate(q["options"]):
                    rect = pygame.Rect(120,230+i*45,400,35)
                    if rect.collidepoint(event.pos):
                        if opt == q["a"]:
                            answered.add(question_cells[current_q])
                            correct_sound.play()
                        show_question = False

    # ================= VẼ =================
    screen.fill(BLACK)

    for y in range(ROWS):
        for x in range(COLS):
            if maze[y][x] == 1:
                pygame.draw.rect(screen, BLUE, (x*TILE,y*TILE,TILE,TILE))
            else:
                pygame.draw.circle(screen, DOT, (x*TILE+20,y*TILE+20), 3)

    for pos in question_cells:
        if pos not in answered:
            pygame.draw.circle(screen, YELLOW, (pos[0]*TILE+20,pos[1]*TILE+20), 8)

    pygame.draw.circle(screen, GREEN, (player[0]*TILE+20,player[1]*TILE+20), 12)

    draw_text("GAME MÊ CUNG CÂU HỎI", 20, HEIGHT-130, YELLOW, title_font)
    draw_text(f"Đã trả lời: {len(answered)}/{len(question_cells)}", 20, HEIGHT-80)

    if tuple(player) in question_cells and tuple(player) not in answered:
        if not show_question:
            current_q = question_cells.index(tuple(player))
            show_question = True

    if show_question:
        pygame.draw.rect(screen, GRAY, (60,90,WIDTH-120,320))
        pygame.draw.rect(screen, BLACK, (60,90,WIDTH-120,320),2)

        close_btn = pygame.Rect(WIDTH-130,100,50,30)
        pygame.draw.rect(screen, RED, close_btn)
        draw_text("X", WIDTH-115, 100, WHITE, big_font)

        q = questions[current_q]
        draw_text(q["q"], 80, 120, BLACK, big_font)

        if q["type"] == "text":
            pygame.draw.rect(screen, BLACK, (80,200,300,40),2)
            draw_text(user_input, 90, 210, BLACK)
        else:
            for i,opt in enumerate(q["options"]):
                rect = pygame.Rect(120,230+i*45,400,35)
                pygame.draw.rect(screen, BLACK, rect,2)
                draw_text(opt, 130, 235+i*45, BLACK)

    pygame.display.update()
    clock.tick(60)
