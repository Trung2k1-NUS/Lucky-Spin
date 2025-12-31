import pygame, sys, random, math

pygame.init()
WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ĐƯỜNG ĐẾN TRƯỜNG AN TOÀN")

FONT = pygame.font.SysFont("arial", 22)
BIG = pygame.font.SysFont("arial", 36, bold=True)
clock = pygame.time.Clock()

# ================= BẢN ĐỒ (0:cỏ, 1:đường, 2:nhà, 3:trường) =================
MAP = [
 [0,1,1,1,0,2,0],
 [0,1,0,1,1,1,0],
 [2,1,0,0,0,1,3],
 [0,1,1,1,0,1,0],
 [0,0,0,1,2,1,0]
]

ROWS, COLS = len(MAP), len(MAP[0])
TILE = 90
OX, OY = 80, 80

# ================= CÂU HỎI TẠI NHÀ =================
questions = {
    (0,5):("2 + 2 = 4?", True),
    (2,0):("CPU là bộ xử lí?", True),
    (4,4):("1 byte = 10 bit?", False)
}
answered = set()

# ================= NHÂN VẬT =================
px, py = 1, 0
score = 0
state = "GAME"   # GAME | QUESTION | REWARD
current_q = None

# ================= PHẦN THƯỞNG =================
rewards = ["+10 điểm", "+20 điểm", "Nhân đôi điểm", "Chúc mừng 🎉"]
reward_text = ""

# ================= HÀM VẼ =================
def draw_tile(r, c):
    x = OX + c*TILE
    y = OY + r*TILE
    t = MAP[r][c]

    if t == 0:  # cỏ
        pygame.draw.rect(screen, (60,180,75),(x,y,TILE,TILE),border_radius=18)
    if t == 1:  # đường
        pygame.draw.rect(screen, (120,120,120),(x+20,y+20,TILE-40,TILE-40),border_radius=25)
    if t == 2:  # nhà
        pygame.draw.rect(screen, (255,215,0),(x+15,y+15,TILE-30,TILE-30),border_radius=12)
        roof = [(x+15,y+15),(x+TILE/2,y-5),(x+TILE-15,y+15)]
        pygame.draw.polygon(screen,(200,100,50),roof)
    if t == 3:  # trường
        pygame.draw.rect(screen, (100,149,237),(x+10,y+10,TILE-20,TILE-20),border_radius=15)
        text = FONT.render("SCHOOL",True,(255,255,255))
        screen.blit(text,(x+12,y+TILE//2-10))

def draw_map():
    for r in range(ROWS):
        for c in range(COLS):
            draw_tile(r,c)

def draw_player():
    x = OX + px*TILE + TILE//2
    y = OY + py*TILE + TILE//2
    pygame.draw.circle(screen,(255,0,0),(x,y),18)

def popup(text):
    s = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    s.fill((0,0,0,160))
    screen.blit(s,(0,0))
    pygame.draw.rect(screen,(255,255,255),(200,220,500,200),border_radius=20)
    lines = [text,"Nhấn Y = ĐÚNG | N = SAI"]
    for i,l in enumerate(lines):
        img = FONT.render(l,True,(0,0,0))
        screen.blit(img,(WIDTH//2-img.get_width()//2,260+i*40))

def draw_reward():
    screen.fill((30,30,60))
    title = BIG.render("VÒNG QUAY THƯỞNG 🎡",True,(255,255,255))
    screen.blit(title,(WIDTH//2-title.get_width()//2,120))

    cx, cy = WIDTH//2, HEIGHT//2+40
    pygame.draw.circle(screen,(255,215,0),(cx,cy),100,6)

    txt = BIG.render(reward_text,True,(255,255,0))
    screen.blit(txt,(WIDTH//2-txt.get_width()//2,cy-20))

# ================= VÒNG LẶP GAME =================
while True:
    screen.fill((30,200,100))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()

        if state == "GAME" and event.type == pygame.KEYDOWN:
            dx, dy = 0, 0
            if event.key == pygame.K_LEFT: dx = -1
            if event.key == pygame.K_RIGHT: dx = 1
            if event.key == pygame.K_UP: dy = -1
            if event.key == pygame.K_DOWN: dy = 1

            nx, ny = px+dx, py+dy
            if 0<=nx<COLS and 0<=ny<ROWS and MAP[ny][nx] != 0:
                px, py = nx, ny
                if MAP[ny][nx] == 2 and (ny,nx) in questions and (ny,nx) not in answered:
                    current_q = (ny,nx)
                    state = "QUESTION"
                if MAP[ny][nx] == 3 and len(answered) == len(questions):
                    reward_text = random.choice(rewards)
                    state = "REWARD"

        elif state == "QUESTION" and event.type == pygame.KEYDOWN:
            correct = questions[current_q][1]
            if event.key == pygame.K_y and correct:
                score += 10
                answered.add(current_q)
                state = "GAME"
            elif event.key == pygame.K_n and not correct:
                answered.add(current_q)
                state = "GAME"
            elif event.key in (pygame.K_y, pygame.K_n):
                state = "GAME"

        elif state == "REWARD" and event.type == pygame.KEYDOWN:
            pygame.quit(); sys.exit()

    # ====== VẼ ======
    if state == "GAME":
        draw_map()
        draw_player()
        t = FONT.render(f"Điểm: {score}",True,(0,0,0))
        screen.blit(t,(20,20))

    elif state == "QUESTION":
        draw_map()
        draw_player()
        popup(questions[current_q][0])

    elif state == "REWARD":
        draw_reward()

    pygame.display.flip()
    clock.tick(60)
