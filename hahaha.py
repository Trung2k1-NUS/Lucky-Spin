import pygame, sys, random

# ================== KHỞI TẠO ==================
pygame.init()
WIDTH, HEIGHT = 900, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ĐƯỜNG ĐẾN TRƯỜNG AN TOÀN")

clock = pygame.time.Clock()
FONT = pygame.font.Font(None, 26)
BIG = pygame.font.Font(None, 40)

# ================== LOAD ẢNH ==================
TILE = 90

def load_img(name):
    img = pygame.image.load("assets/" + name).convert_alpha()
    return pygame.transform.scale(img, (TILE, TILE))

grass = load_img("grass.png")
road = load_img("road.png")
house = load_img("house.png")
school = load_img("school.png")
player_img = load_img("player.png")

# ================== BẢN ĐỒ ==================
# 0: cỏ, 1: đường, 2: nhà, 3: trường
MAP = [
 [0,1,1,1,0,2,0],
 [0,1,0,1,1,1,0],
 [2,1,0,0,0,1,3],
 [0,1,1,1,0,1,0],
 [0,0,0,1,2,1,0]
]

ROWS, COLS = len(MAP), len(MAP[0])
OX, OY = 80, 80

# ================== CÂU HỎI ==================
questions = {
    (0,5): ("2 + 2 = 4 ?", True),
    (2,0): ("CPU là bộ xử lí ?", True),
    (4,4): ("1 byte = 10 bit ?", False)
}
answered = set()

# ================== NHÂN VẬT ==================
px, py = 1, 0
score = 0
state = "GAME"   # GAME | QUESTION | REWARD
current_cell = None
reward_text = ""

rewards = ["+10 điểm", "+20 điểm", "Nhân đôi điểm", "Chúc mừng 🎉"]

# ================== HÀM VẼ ==================
def draw_map():
    for r in range(ROWS):
        for c in range(COLS):
            x = OX + c*TILE
            y = OY + r*TILE
            if MAP[r][c] == 0:
                screen.blit(grass, (x,y))
            elif MAP[r][c] == 1:
                screen.blit(road, (x,y))
            elif MAP[r][c] == 2:
                screen.blit(house, (x,y))
            elif MAP[r][c] == 3:
                screen.blit(school, (x,y))

def draw_player():
    x = OX + px*TILE
    y = OY + py*TILE
    screen.blit(player_img, (x,y))

def draw_question(text):
    s = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    s.fill((0,0,0,160))
    screen.blit(s, (0,0))

    pygame.draw.rect(screen, (255,255,255), (200,220,500,200), border_radius=20)
    q = FONT.render(text, True, (0,0,0))
    guide = FONT.render("Nhấn Y = Đúng | N = Sai", True, (0,0,0))
    screen.blit(q, (WIDTH//2 - q.get_width()//2, 260))
    screen.blit(guide, (WIDTH//2 - guide.get_width()//2, 310))

def draw_reward():
    screen.fill((40,40,80))
    title = BIG.render("VÒNG QUAY THƯỞNG 🎡", True, (255,255,255))
    screen.blit(title, (WIDTH//2-title.get_width()//2, 150))
    txt = BIG.render(reward_text, True, (255,215,0))
    screen.blit(txt, (WIDTH//2-txt.get_width()//2, 300))

# ================== GAME LOOP ==================
while True:
    screen.fill((50,200,100))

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
                    current_cell = (ny,nx)
                    state = "QUESTION"

                if MAP[ny][nx] == 3 and len(answered) == len(questions):
                    reward_text = random.choice(rewards)
                    state = "REWARD"

        elif state == "QUESTION" and event.type == pygame.KEYDOWN:
            correct = questions[current_cell][1]
            if (event.key == pygame.K_y and correct) or (event.key == pygame.K_n and not correct):
                score += 10
            answered.add(current_cell)
            state = "GAME"

        elif state == "REWARD" and event.type == pygame.KEYDOWN:
            pygame.quit(); sys.exit()

    #
