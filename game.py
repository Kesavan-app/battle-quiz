import pygame
import sys
import random

pygame.init()

# ----------------------------- SCREEN SETUP -----------------------------
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Quiz Battle")

# ----------------------------- COLORS & FONTS -----------------------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 100, 255)
toggled_ui = False
toggled_ssj = False
font = pygame.font.SysFont("arial", 24)
big_font = pygame.font.SysFont("arial", 36)

# ----------------------------- CLOCK -----------------------------
FPS = 60
clock = pygame.time.Clock()

# ----------------------------- BACKGROUND -----------------------------
bg = pygame.Surface((WIDTH, HEIGHT))
bg.fill((30, 30, 60))
bg_x = 0

# ----------------------------- UTILITY FUNCTIONS -----------------------------
def scale_img(img, w=120, h=90):
    return pygame.transform.scale(img, (w, h))

def scale_enemy(img, w=160, h=90):
    return pygame.transform.scale(img, (w, h))


# ----------------------------- PLAYER ANIMATIONS -----------------------------
goku_forward_frames = [scale_img(pygame.image.load(f"goku/goku_forward/goku_f{i}.png").convert_alpha()) for i in range(1, 11)]
goku_backward_frames = [scale_img(pygame.image.load(f"goku/goku_backword/goku_b{i}.png").convert_alpha()) for i in range(1, 11)]
goku_idle= [scale_img(pygame.image.load(f"goku/goku_idle/gi{i}.png").convert_alpha()) for i in range(1, 5)]
goku_idle_frames = goku_idle  # <<< FIX: alias so references to goku_idle_frames work
goku_blast_forward_frames = [scale_img(pygame.image.load(f"goku/goku_blast_forward/goku_fw{i}.png").convert_alpha()) for i in range(1, 5)]
goku_blast_backward_frames = [scale_img(pygame.image.load(f"goku/goku_blast_backward/goku_bb{i}.png").convert_alpha()) for i in range(1, 6)]
goku_side_blast_forward_frames = [scale_img(pygame.image.load(f"goku/goku_bl_for/goku_forw_b{i}.png").convert_alpha()) for i in range(1, 5)]
goku_side_blast_backward_frames = [scale_img(pygame.image.load(f"goku/goku_bl_back/goku_bac_b{i}.png").convert_alpha()) for i in range(1, 5)]
goku_rage_frames = [scale_img(pygame.image.load(f"goku/goku_rage/rage_{i}.png").convert_alpha(), 160, 90) for i in range(1, 8)]
goku_ui_frames = [scale_img(pygame.image.load(f"C:/Users/yogac/Desktop/game/goku/goku_ui/ui{i}.png").convert_alpha()) for i in range(1, 37)]
goku_ssj_frames = [scale_img(pygame.image.load(f"C:/Users/yogac/Desktop/game/goku/goku_ss/gs{i}.png").convert_alpha()) for i in range(1, 13)]
goku_ui_idle_frames = [scale_img(pygame.image.load(f"C:/Users/yogac/Desktop/game/goku/goku_ui_idle/ui_idle{i}.png").convert_alpha()) for i in range(1, 6)]
goku_ssj_idle_frames = [scale_img(pygame.image.load(f"C:/Users/yogac/Desktop/game/goku/goku_ss_idle/goku_ss_idle{i}.png").convert_alpha()) for i in range(1, 6)]


# ----------------------------- PLAYER VARIABLES -----------------------------
player = goku_idle[0].get_rect()
player.topleft = (300, HEIGHT - 100)
player_speed = 3
goku_anim_index = 0
goku_anim_timer = 0
goku_direction = "idle"
current_goku_frame = goku_idle[0]

blast_active = False
blast_finished = False
blast_anim_index = 0
blast_timer = 0
holding_blast_pose = False
last_blast_direction = None
last_blast_frame = None
blast_hold_start = 0
blast_hold_duration = 300

active_side_blasts = []

player_rage = 5
max_rage = 5
rage_active = False
rage_anim_index = 0
rage_anim_timer = 0
rage_hold = False
last_rage_frame = None
rage_hold_start = 0

ui_active = False
ui_anim_index = 0
ui_anim_timer = 0
ui_hold = False
ui_hold_start = 0
ui_last_frame = None
ui_mode = False

ssj_active = False
ssj_anim_index = 0
ssj_anim_timer = 0
ssj_hold = False
ssj_hold_start = 0
ssj_last_frame = None
ssj_mode = False

# ----------------------------- ENEMY ANIMATIONS -----------------------------
enemy1_idle = scale_enemy(pygame.image.load("jiran/jiran_idle.png").convert_alpha())
enemy1_forward_frames = [scale_enemy(pygame.image.load(f"jiran/jiran_forward/gf{i}.png").convert_alpha()) for i in range(1, 11)]
enemy1_backward_frames = [scale_enemy(pygame.image.load(f"jiran/jiran_backword/gb{i}.png").convert_alpha()) for i in range(1, 11)]
enemy1_rage_frames = [scale_enemy(pygame.image.load(f"jiran/jiran_rage/jir{i}.png").convert_alpha()) for i in range(1, 8)]

enemy_sets = [{"idle": enemy1_idle, "forward": enemy1_forward_frames, "backward": enemy1_backward_frames, "rage": enemy1_rage_frames}]
enemy_image_index = 0
enemy = None
enemy_active = False
enemy_speed = 2
enemy_health = 6

# ----------------------------- ENEMY RAGE VARIABLES -----------------------------
enemy_rage_active = False
enemy_rage_index = 0
enemy_rage_timer = 0
enemy_last_health = 3
enemy_rage_hold = False
enemy_rage_frame = None
enemy_rage_hold_start = 0
enemy_damage_count = 0  # counts health drops for rage trigger

# ----------------------------- QUIZ DATA -----------------------------
questions = [
    {"question": "Which function gets input from user?", "options": ["input()", "scan()", "get()", "read()"], "answer": "input()"},
    {"question": "How to print something?", "options": ["echo()", "printf()", "print()", "write()"], "answer": "print()"},
    {"question": "Symbol for comment in Python?", "options": ["#", "//", "/* */", "--"], "answer": "#"},
    {"question": "How to get length of a list?", "options": ["size()", "length()", "len()", "count()"], "answer": "len()"},
    {"question": "What does int('10') return?", "options": ["'10'", "10", "1.0", "Error"], "answer": "10"},
    {"question": "What is the keyword to define a function?", "options": ["function", "def", "define", "func"], "answer": "def"},
]

quiz_active = False
current_question = None
selected_option = None
score = 0
game_over = False
player_health = 10
quiz_delay_timer = 0
quiz_delay_active = False

# ----------------------------- FUNCTIONS -----------------------------
def spawn_enemy():
    global enemy, enemy_active, enemy_image_index, enemy_health, enemy_last_health, enemy_damage_count
    spawn_x = random.randint(100, WIDTH-150)
    rect = pygame.Rect(spawn_x, HEIGHT - 100, 50, 80)
    frames = enemy_sets[enemy_image_index]
    enemy = {
        "rect": rect,
        "question": random.choice(questions),
        "frames": frames,
        "anim_index": 0,
        "anim_timer": 0,
        "direction": "idle",
        "move_timer": 0,
        "move_state": random.choice(["forward","backward","idle"]),
        "move_duration": random.randint(30,120)
    }
    enemy_active = True
    enemy_health = 6
    enemy_last_health = enemy_health
    enemy_damage_count = 0  # reset counter

def draw_background():
    global bg_x
    bg_x -= 2
    if bg_x <= -WIDTH:
        bg_x = 0
    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x + WIDTH, 0))

def draw_player():
    global goku_anim_index, goku_anim_timer, current_goku_frame,ssj_mode,ui_mode
    global blast_active, blast_finished, blast_timer, blast_anim_index
    global goku_direction, holding_blast_pose, last_blast_direction, last_blast_frame
    global blast_hold_start, rage_active, rage_anim_index, rage_anim_timer
    global rage_hold, last_rage_frame, rage_hold_start, player_rage

    # --------------------- ULTRA INSTIC ---------------------
    global ui_active, ui_anim_index, ui_anim_timer, ui_hold, ui_hold_start, ui_last_frame

    if ui_active:
        ui_anim_timer += 0.08  # slower animation
        if ui_anim_timer >= 1:
            ui_anim_timer = 0
            ui_anim_index += 1

        if ui_anim_index >= len(goku_ui_frames):
            ui_anim_index = 0
            ui_active = False
            ui_hold = True
            ui_last_frame = goku_ui_frames[-1]
            ui_hold_start = pygame.time.get_ticks()
            ssj_mode=False
            ui_mode = True 
        
        current_goku_frame = goku_ui_frames[min(ui_anim_index, len(goku_ui_frames) - 1)]
        screen.blit(current_goku_frame, player)
        return
    
    else:
        if ui_mode :
            frames = goku_ui_idle_frames
        else:
            frames = goku_idle

    if ui_hold and ui_last_frame:
        current_time = pygame.time.get_ticks()
        if current_time - ui_hold_start >= 400:
            ui_hold = False
            ui_last_frame = None
        else:
            screen.blit(ui_last_frame, player)
            return
    #----------------------SUPER SAYAN-----------------------
    global ssj_active, ssj_anim_index, ssj_anim_timer, ssj_hold, ssj_hold_start, ssj_last_frame

    if ssj_active:
        ssj_anim_timer += 0.08  # slower animation
        if ssj_anim_timer >= 1:
            ssj_anim_timer = 0
            ssj_anim_index += 1

        if ssj_anim_index >= len(goku_ssj_frames):
            ssj_anim_index = 0
            ssj_active = False
            ssj_hold = True
            ssj_last_frame = goku_ssj_frames[-1]
            ssj_hold_start = pygame.time.get_ticks()
            ssj_mode = True

        current_gokussj_frame = goku_ssj_frames[min(ssj_anim_index, len(goku_ssj_frames) - 1)]
        screen.blit(current_gokussj_frame, player)
        return
    else:
        if ssj_mode :
            frames = goku_ssj_idle_frames
        else:
            frames = goku_idle

    if ssj_hold and ssj_last_frame:
        current_time = pygame.time.get_ticks()
        if current_time - ssj_hold_start >= 400:
            ssj_hold = False
            ssj_last_frame = None
        else:
            screen.blit(ssj_last_frame, player)
            return  
    # --------------------- RAGE ANIMATION ---------------------
    if rage_active:
        rage_anim_timer += 0.15
        if rage_anim_timer >= 1:
            rage_anim_timer = 0
            rage_anim_index += 1

        if rage_anim_index >= len(goku_rage_frames):
            rage_anim_index = 0
            rage_active = False
            rage_hold = True
            last_rage_frame = goku_rage_frames[-1] if goku_rage_frames else goku_idle[0]
            rage_hold_start = pygame.time.get_ticks()
            player_rage = min(player_rage + 0, max_rage)

        current_goku_frame = goku_rage_frames[min(rage_anim_index, len(goku_rage_frames)-1)] if goku_rage_frames else goku_idle[0]
        screen.blit(current_goku_frame, player)
        return

    # --------------------- HOLD LAST RAGE POSE ---------------------
    if rage_hold and last_rage_frame:
        current_time = pygame.time.get_ticks()
        if current_time - rage_hold_start >= 300:
            rage_hold = False
            last_rage_frame = None
            goku_direction = "idle"
            goku_anim_index = 0
        else:
            screen.blit(last_rage_frame, player)
            return

    # --------------------- SELF-BLAST ---------------------
    if blast_active:
        frames = goku_blast_forward_frames if goku_direction == "blast_forward" else goku_blast_backward_frames
        if not frames: frames = goku_idle
        blast_timer += 0.03
        if blast_timer >= 1:
            blast_timer = 0
            blast_anim_index += 1
            if blast_anim_index >= len(frames):
                sb_frame = goku_side_blast_forward_frames[0] if goku_direction == "blast_forward" else goku_side_blast_backward_frames[0]
                spawn_x = player.right if goku_direction == "blast_forward" else player.left - sb_frame.get_width()
                layer = "front" if goku_direction == "blast_forward" else "behind"

                active_side_blasts.append({
                    "direction": goku_direction,
                    "x": spawn_x,
                    "y": player.y + 20,
                    "anim_index": 0,
                    "timer": 0,
                    "layer": layer
                })

                blast_active = False
                blast_finished = True
                holding_blast_pose = True
                last_blast_direction = goku_direction
                last_blast_frame = frames[-1]
                blast_hold_start = pygame.time.get_ticks()

        blast_index_clamped = min(blast_anim_index, len(frames)-1)
        current_goku_frame = frames[blast_index_clamped]
        screen.blit(current_goku_frame, player)
        return

    # --------------------- HOLD LAST BLAST POSE ---------------------
    if holding_blast_pose and last_blast_frame:
        current_time = pygame.time.get_ticks()
        if current_time - blast_hold_start >= blast_hold_duration:
            holding_blast_pose = False
            last_blast_frame = None
            last_blast_direction = None
            goku_direction = "idle"
            goku_anim_index = 0
        else:
            screen.blit(last_blast_frame, player)
            return

    # --------------------- NORMAL ANIMATION ---------------------
    if goku_direction == "forward":
        frames = goku_forward_frames
    elif goku_direction == "backward":
        frames = goku_backward_frames
    else:
        if ssj_mode :
            frames = goku_ssj_idle_frames
        elif ui_mode:
            frames = goku_ui_idle_frames
        else:
            frames=goku_idle
        

    if not frames: frames = goku_idle_frames
    anim_speed = 0.12 if goku_direction in ["forward","backward"] else 0.03
    goku_anim_timer += anim_speed
    if goku_anim_timer >= 1:
        goku_anim_timer = 0
        goku_anim_index = (goku_anim_index + 1) % len(frames)

    goku_anim_index = min(goku_anim_index, len(frames)-1)
    current_goku_frame = frames[goku_anim_index]
    screen.blit(current_goku_frame, player)

def draw_side_blasts(layer=None):
    for blast in active_side_blasts[:]:
        if layer and blast.get("layer") != layer:
            continue
        frames = goku_side_blast_forward_frames if blast["direction"] == "blast_forward" else goku_side_blast_backward_frames
        if not frames: frames = goku_idle
        blast["timer"] += 0.3
        if blast["timer"] >= 1:
            blast["timer"] = 0
            blast["anim_index"] += 1
            if blast["anim_index"] >= len(frames):
                try: active_side_blasts.remove(blast)
                except ValueError: pass
                continue
        frame = frames[min(blast["anim_index"], len(frames)-1)]
        screen.blit(frame, (blast["x"], blast["y"]))

# --------------------- ENEMY DRAW ---------------------
def draw_enemy():
    global enemy_rage_active, enemy_rage_index, enemy_rage_timer, enemy_rage_hold, enemy_rage_frame
    global enemy_rage_hold, enemy_rage_frame, enemy_rage_hold_start 

    if not enemy or not enemy_active:
        return

    # --------------------- RAGE ANIMATION ---------------------
    if enemy_rage_active:
        enemy_rage_timer += 0.15
        if enemy_rage_timer >= 1:
            enemy_rage_timer = 0
            enemy_rage_index += 1
            if enemy_rage_index >= len(enemy["frames"]["rage"]):
                enemy_rage_index = 0
                enemy_rage_active = False
                enemy_rage_hold = True
                enemy_rage_frame = enemy["frames"]["rage"][-1]
                enemy_rage_hold_start = pygame.time.get_ticks()
        frame = enemy["frames"]["rage"][min(enemy_rage_index, len(enemy["frames"]["rage"])-1)]
        screen.blit(frame, enemy["rect"])
        return

    if enemy_rage_hold and enemy_rage_frame:
        current_time = pygame.time.get_ticks()
        if current_time - enemy_rage_hold_start >= 400:
            enemy_rage_hold = False
            enemy_rage_frame = None
        else:
            screen.blit(enemy_rage_frame, enemy["rect"])
            return

    # --------------------- NORMAL ENEMY ANIMATION ---------------------
    frames = enemy["frames"]
    if enemy["direction"] == "forward":
        frame_list = frames.get("forward", [])
        frame = frame_list[enemy["anim_index"] % len(frame_list)] if frame_list else frames.get("idle")
    elif enemy["direction"] == "backward":
        frame_list = frames.get("backward", [])
        frame = frame_list[enemy["anim_index"] % len(frame_list)] if frame_list else frames.get("idle")
    else:
        frame = frames.get("idle")
    screen.blit(frame, enemy["rect"])

# --------------------- ENEMY AI ---------------------
def enemy_ai():
    global enemy_rage_active, enemy_last_health, enemy_damage_count

    if not enemy or not enemy_active:
        return

    # --------------------- AUTO-RAGE TRIGGER ---------------------
    if enemy_health < enemy_last_health:
        damage_taken = enemy_last_health - enemy_health
        enemy_damage_count += damage_taken
        while enemy_damage_count >= 2:
            enemy_rage_active = True
            enemy_rage_index = 0
            enemy_rage_timer = 0
            enemy_damage_count -= 2
        enemy_last_health = enemy_health

    # Movement logic
    enemy["move_timer"] += 1
    if enemy["move_timer"] >= enemy["move_duration"]:
        if enemy["move_state"] == "forward":
            enemy["move_state"] = "idle"
            enemy["next_move"] = "backward"
        elif enemy["move_state"] == "backward":
            enemy["move_state"] = "idle"
            enemy["next_move"] = "forward"
        elif enemy["move_state"] == "idle":
            enemy["move_state"] = enemy.get("next_move","forward")
        enemy["move_timer"] = 0
        enemy["move_duration"] = random.randint(FPS*2, FPS*3)

    # Apply movement
    if enemy["move_state"] == "forward":
        enemy["rect"].x += enemy_speed
        enemy["direction"] = "forward"
    elif enemy["move_state"] == "backward":
        enemy["rect"].x -= enemy_speed
        enemy["direction"] = "backward"
    else:
        enemy["direction"] = "idle"

    # ------------------ CLAMP ENEMY INSIDE SCREEN ------------------
    if enemy["rect"].left < 0:
        enemy["rect"].left = 0
        enemy["move_state"] = "forward"
    elif enemy["rect"].right > WIDTH:
        enemy["rect"].right = WIDTH
        enemy["move_state"] = "backward"


    # Animation timer
    frames = enemy["frames"]
    if enemy["direction"] == "forward":
        enemy["anim_timer"] += 0.15
        if enemy["anim_timer"] >= 1:
            enemy["anim_timer"] = 0
            enemy["anim_index"] = (enemy["anim_index"] + 1) % len(frames.get("forward", [frames["idle"]]))
    elif enemy["direction"] == "backward":
        enemy["anim_timer"] += 0.15
        if enemy["anim_timer"] >= 1:
            enemy["anim_timer"] = 0
            enemy["anim_index"] = (enemy["anim_index"] + 1) % len(frames.get("backward", [frames["idle"]]))
    else:
        enemy["anim_index"] = 0
        enemy["anim_timer"] = 0

# --------------------- QUIZ ---------------------
def handle_quiz():
    global quiz_active, current_question, selected_option
    current_question = random.choice(questions)
    quiz_active = True
    selected_option = None

def check_quiz_answer(index):
    global quiz_active, selected_option, score, player_health, enemy_health, game_over, enemy_active
    selected = current_question["options"][index]
    if selected == current_question["answer"]:
        score += 1
        enemy_health -= 1
        if enemy_health <= 0:
            enemy_active = False
    else:
        player_health -= 1
        if player_health <= 0:
            game_over = True
    selected_option = None
    quiz_active = False

def draw_quiz(q):
    screen.fill(GRAY)
    draw_text_centered("QUIZ!", big_font, BLACK, 40)
    draw_text_centered(q["question"], font, BLACK, 100)
    for i, option in enumerate(q["options"]):
        color = GREEN if selected_option == i else WHITE
        pygame.draw.rect(screen, color, (200, 160 + i * 50, 400, 40))
        text_render = font.render(option, True, BLACK)
        text_rect = text_render.get_rect(center=(WIDTH//2, 180 + i*50))
        screen.blit(text_render, text_rect)

# --------------------- HUD ---------------------
def draw_health_bar(x, y, health, max_health, color):
    BAR_WIDTH = 100
    BAR_HEIGHT = 15
    fill = (health / max_health) * BAR_WIDTH
    outline_rect = pygame.Rect(x, y, BAR_WIDTH, BAR_HEIGHT)
    fill_rect = pygame.Rect(x, y, fill, BAR_HEIGHT)
    pygame.draw.rect(screen, color, fill_rect)
    pygame.draw.rect(screen, WHITE, outline_rect, 2)

def draw_hud():
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))
    draw_health_bar(10, 70, player_health, 10, GREEN)
    displayed_rage = max(0, min(player_rage, max_rage))
    draw_health_bar(10, 95, displayed_rage, max_rage, BLUE)
    if enemy_active:
        draw_health_bar(WIDTH - 110, 70, enemy_health, 6, RED)



# --------------------- GAME OVER ---------------------
def game_over_screen():
    screen.fill(BLACK)
    draw_text_centered("GAME OVER", big_font, RED, HEIGHT // 2 - 50)
    draw_text_centered(f"Score: {score}", font, WHITE, HEIGHT // 2)
    draw_text_centered("Press R to Restart or Q to Quit", font, WHITE, HEIGHT // 2 + 50)

def draw_text_centered(text, font, color, y):
    render = font.render(text, True, color)
    rect = render.get_rect(center=(WIDTH // 2, y))
    screen.blit(render, rect)

def reset_game():
    global player_health, enemy_health, score, game_over, enemy_active, enemy_image_index, player, active_side_blasts
    global holding_blast_pose, last_blast_direction, last_blast_frame, player_rage
    global rage_active, rage_anim_index, rage_anim_timer, rage_hold, last_rage_frame
    global enemy_last_health, enemy_rage_active, enemy_rage_index, enemy_rage_timer, enemy_rage_hold, enemy_rage_frame
    global enemy_damage_count,toggled_ssj,toggled_ui,ui_mode

    toggled_ui = False
    toggled_ssj = False
    ui_mode= False
    ssj_mode = False
    player_health = 10
    enemy_health = 6
    enemy_last_health = enemy_health
    enemy_damage_count = 0
    score = 0
    game_over = False
    enemy_active = False
    enemy_image_index = 0
    active_side_blasts = []
    player.topleft = (300, HEIGHT - 100)
    holding_blast_pose = False
    last_blast_direction = None
    last_blast_frame = None
    player_rage = max_rage
    rage_active = False
    rage_anim_index = 0
    rage_anim_timer = 0
    rage_hold = False
    last_rage_frame = None

    enemy_rage_active = False
    enemy_rage_index = 0
    enemy_rage_timer = 0
    enemy_rage_hold = False
    enemy_rage_frame = None

    spawn_enemy()
# ----------------------------- MAIN LOOP -----------------------------
def main():
    global bg_x, quiz_active, selected_option, game_over, goku_direction
    global blast_active, blast_finished, blast_anim_index, blast_timer
    global quiz_delay_timer, quiz_delay_active, holding_blast_pose, last_blast_direction, last_blast_frame
    global rage_active, player_rage
    global ui_active, ui_anim_index, ui_anim_timer, ui_hold, ui_last_frame, ui_hold_start
    global ssj_active,ssj_anim_index,ssj_anim_timer,ssj_hold, ssj_last_frame, ssj_hold_start
    global player_health,toggled_ui,toggled_ssj,ui_mode,ssj_mode
    spawn_enemy()
    run = True

    prev_keys = pygame.key.get_pressed()

    while run:
        clock.tick(FPS)
        keys = pygame.key.get_pressed()

        just_pressed_right = keys[pygame.K_RIGHT] and not prev_keys[pygame.K_RIGHT]
        just_pressed_left = keys[pygame.K_LEFT] and not prev_keys[pygame.K_LEFT]

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if game_over:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        reset_game()
                    elif event.key == pygame.K_q:
                        run = False

            elif quiz_active:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1: check_quiz_answer(0)
                    elif event.key == pygame.K_2: check_quiz_answer(1)
                    elif event.key == pygame.K_3: check_quiz_answer(2)
                    elif event.key == pygame.K_4: check_quiz_answer(3)

            else:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and not blast_active:
                        if keys[pygame.K_RIGHT]:
                            goku_direction = "blast_forward"
                        elif keys[pygame.K_LEFT]:
                            goku_direction = "blast_backward"
                        else:
                            goku_direction = "blast_forward"
                        blast_active = True
                        blast_finished = False
                        blast_anim_index = 0
                        blast_timer = 0

                    if event.key == pygame.K_k and not rage_active:
                        player_rage = max_rage
                        rage_active = True
                        rage_anim_index = 0
                        rage_anim_timer = 0

        if player_health == 6 and not ui_active and not toggled_ui:
            ui_active = True
            toggled_ui = True
            player_health = 10
            ui_anim_index = 0
            ui_anim_timer = 0

        if player_health == 8 and not ssj_active and not toggled_ssj:
            ssj_active = True
            toggled_ssj = True
            player_health = min(player_health + 2, 10)
            ssj_anim_index = 0
            ssj_anim_timer = 0


        if not game_over and not quiz_active:
            draw_background()

            if not blast_active and not holding_blast_pose:
                if keys[pygame.K_RIGHT] and player.right < WIDTH:
                    player.x += player_speed
                    goku_direction = "forward"
                elif keys[pygame.K_LEFT] and player.left > 0:
                    player.x -= player_speed
                    goku_direction = "backward"
                else:
                    goku_direction = "idle"

                if just_pressed_right or just_pressed_left:
                    if player_rage > 0:
                        player_rage -= 1
                        if player_rage < 0:
                            player_rage = 0

            if blast_finished:
                blast_finished = False
                quiz_delay_timer = pygame.time.get_ticks()
                quiz_delay_active = True

            if quiz_delay_active:
                if pygame.time.get_ticks() - quiz_delay_timer >= 650:
                    quiz_delay_active = False
                    handle_quiz()

            enemy_ai()
            draw_enemy()
            draw_side_blasts(layer="behind")
            draw_player()
            draw_side_blasts(layer="front")
            draw_hud()

        elif quiz_active:
            draw_quiz(current_question)
        else:
            game_over_screen()

        pygame.display.update()
        prev_keys = keys

if __name__ == "__main__":
    main()
    pygame.quit()
    sys.exit()
