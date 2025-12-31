import pygame, sys

pygame.init()

# ================= CẤU HÌNH =================
TILE = 40
maze = [
[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
[1,0,0,0,1,0,0,3,0,0,1,0,0,0,1],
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
HEIGHT = ROWS * TILE + 120

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("GAME MÊ CUNG CÂU HỎI")

font = pygame.font.SysFont("arial", 22)
big_font = pygame.font.SysFont("arial", 28, bold=True)

# ================= MÀU =================
BLUE = (0,180,255)
BLACK = (0,0,0)
DOT = (180,0,255)
WHITE = (255,255,255)
YELLOW = (255,220,0)
GREEN = (0,200,120)
RED = (220,60,60)

# ================= CÂU HỎI =================
questions = [
 {"type":"text","q":"2 + 3 = ?","a":"5"},
 {"type":"mcq","q":"Thủ đô VN?","options":["Huế","Hà Nội","ĐN","HCM"],"a":"Hà Nội"},
 {"type":"text","q":"5 x 6 = ?","a":"30"},
 {"type":"mcq","q":"Số nguyên tố?","options":["4","6","7","9"],"a":"7"},
 {"type":"text","q":"10 - 4 = ?","a":"6"},
 {"type":"mcq","q":"RAM dùng để?","options":["Lưu tạm","In","Kết nối","Lưu vĩnh viễn"],"a":"Lưu tạm"},
 {"type":"text","q":"8 : 2 = ?","a":"4"},
 {"type":"mcq","q":"Thiết bị nhập?","options":["Chuột","Loa","Màn hình","Máy in"],"a":"Chuột"},
 {"type":"text","q":"9 + 1 = ?","a":"10"},
 {"type":"mcq","q":"Python là?","options":["Game","Ngôn ngữ","Virus","Web"],"a":"Ngôn ngữ"},
]

question_cells = [(7,1),(3,3),(11,1),(5,5),(9,3),(1,5),(13,5),(7,7),(3,1),(11,7)]

answered = set()
current_q = 0

player = [1,1]
show_question = False
show_spin = False
user_input = ""

# ================= HÀM =================
def draw_text(text, x, y, color=WHITE):
    screen.blit(font.render(text, True, color), (x,y))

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
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    q = questions[current_q]
                    if user_input == q["a"]:
                        answered.add(question_cells[current_q])
                        current_q += 1
                    user_input = ""
                    show_question = False
                elif event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                else:
                    user_input += event.unicode

            if event.type == pygame.MOUSEBUTTONDOWN:
                q = questions[current_q]
                if q["type"] == "mcq":
                    mx,my = pygame.mouse.get_pos()
                    for i,opt in enumerate(q["options"]):
                        if 100 < mx < 400 and 350+i*40 < my < 380+i*40:
                            if opt == q["a"]:
                                answered.add(question_cells[current_q])
                                current_q += 1
                            show_question = False

    # ========== VẼ ==========
    screen.fill(BLACK)

    for y in range(ROWS):
        for x in range(COLS):
            if maze[y][x] == 1:
                pygame.draw.rect(screen, BLUE, (x*TILE,y*TILE,TILE,TILE))
            else:
                pygame.draw.circle(screen, DOT, (x*TILE+20,y*TILE+20), 3)

    for i,pos in enumerate(question_cells):
        if pos not in answered:
            pygame.draw.circle(screen, YELLOW, (pos[0]*TILE+20,pos[1]*TILE+20), 8)

    pygame.draw.circle(screen, GREEN, (player[0]*TILE+20,player[1]*TILE+20), 12)

    draw_text(f"Đã trả lời: {len(answered)}/10", 10, HEIGHT-100)

    if tuple(player) in question_cells and tuple(player) not in answered:
        show_question = True

    if show_question:
        pygame.draw.rect(screen, WHITE, (60,100,WIDTH-120,300))
        pygame.draw.rect(screen, BLACK, (60,100,WIDTH-120,300),2)
        q = questions[current_q]
        screen.blit(big_font.render(q["q"], True, BLACK), (80,120))

        if q["type"] == "text":
            pygame.draw.rect(screen, BLACK, (80,200,300,40),2)
            draw_text(user_input,90,210,BLACK)

        else:
            for i,opt in enumerate(q["options"]):
                pygame.draw.rect(screen, BLACK, (100,350+i*40,300,30),2)
                draw_text(opt,110,355+i*40,BLACK)

    if len(answered) == 10:
        show_spin = True

    if show_spin:
        pygame.draw.circle(screen, RED, (WIDTH//2,HEIGHT//2),60)
        draw_text("🎉 CHÚC MỪNG 🎉", WIDTH//2-90, HEIGHT//2+80)

    pygame.display.update()
    clock.tick(60)
