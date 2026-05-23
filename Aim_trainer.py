import pygame, time, math, random
pygame.init()

WIDTH, HEIGHT = 600, 500
ICON = pygame.image.load("Test/Target.jpg")
pygame.transform.scale(ICON, (252, 261))

TARGET_INCREMENT = 700
TARGET_EVENT = pygame.USEREVENT
TARGET_PADDING = 30
BG_COLOR = (0, 25, 50)
RED_COLOR = (243, 18, 18)
LIVES = 3
TOP_BAR_HEIGHT = 40
LABEL_FONT = pygame.font.SysFont("comicsans", 21)
LABEL2_FONT = pygame.font.SysFont("comicsans", 50)

window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Aim Trainer")
pygame.display.set_icon(ICON)

class Button:
    def __init__(self, x, y, width, height, color, hover_color, text, text_color="white"):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.hover_color = hover_color
        self.text = text
        self.text_color = text_color

    def draw(self, window, font, mouse_pos):
        if self.rect.collidepoint(mouse_pos):
            color = self.hover_color 
        else:
            color = self.color
    
        pygame.draw.rect(window, color, self.rect, border_radius=15)
        label = font.render(self.text, True, self.text_color)

        window.blit(label, (
            self.rect.x + (self.rect.width - label.get_width()) / 2,
            self.rect.y + (self.rect.height - label.get_height()) / 2
        ))

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

class Target:
    MAX_SIZE = 30
    GROWTH_RATE = 0.2
    COLOR = "red"
    SEC_COLOR = "white"

    def __init__(self, x, y):
        self.x = x 
        self.y = y
        self.size = 0
        self.grow = True

    def update(self):
        if self.size + self.GROWTH_RATE >= self.MAX_SIZE:
            self.grow = False

        if self.grow:
            self.size += self.GROWTH_RATE
        else:
            self.size -= self.GROWTH_RATE

    def draw(self, window):
        pygame.draw.circle(window, self.COLOR, (self.x, self.y), self.size)
        pygame.draw.circle(window, self.SEC_COLOR, (self.x, self.y), self.size * 0.8)
        pygame.draw.circle(window, self.COLOR, (self.x, self.y), self.size * 0.6)
        pygame.draw.circle(window, self.SEC_COLOR, (self.x, self.y), self.size * 0.4)

    def collide(self, x, y):
        dis = math.sqrt((y - self.y)**2 + (x - self.x)**2)
        return dis <= self.size

def win_opened(window):
    window.fill((190, 202, 231))
    label = LABEL2_FONT.render("Welcome!", 1, "black")
    label_2 = LABEL_FONT.render("Click to start", 1, "black")

    window.blit(label, (get_middle_screen(label), get_middle_screen_height(label) - 30))
    window.blit(label_2, (get_middle_screen(label_2), get_middle_screen_height(label) + 40))
    
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                run = False

def played_again(window):
    window.fill((190, 202, 231))
    label = LABEL2_FONT.render("Click to start", 1, "black")
    window.blit(label, (get_middle_screen(label), get_middle_screen_height(label)))
    
    pygame.display.update()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                run = False

def draw(window, targets):
    window.fill(BG_COLOR)

    for target in targets:
        target.draw(window)

def format_time(secs):
    milli_secs = int(math.floor((secs * 1000 % 1000) / 100))
    seconds = int(round(secs % 60, 1))
    minutes = int(secs // 60)
    
    return f"{minutes:02d}:{seconds:02d}.{milli_secs}"

def draw_top_bar(window, elapsed_time, targets_pressed, lives):
    pygame.draw.rect(window, "grey", (0, 0, WIDTH, TOP_BAR_HEIGHT))
    speed = round(targets_pressed / elapsed_time, 1)

    time_label = LABEL_FONT.render(f"Time: {format_time(elapsed_time)}", 1, "black") 
    speed_label = LABEL_FONT.render(f"Speed: {speed} t/s", 1, "black")
    hits_label = LABEL_FONT.render(f"Hits: {targets_pressed}", 1, "black")
    lives_label = LABEL_FONT.render(f"Lives: {lives}", 1, "black")

    window.blit(time_label, (5, 5))
    window.blit(speed_label, (180, 5))
    window.blit(hits_label, (380, 5))
    window.blit(lives_label, (500, 5))

def get_middle_screen(label):
    return (WIDTH / 2) - (label.get_width() / 2)

def get_middle_screen_height(label):
    return (HEIGHT / 2) - (label.get_height() / 2)

def game_over():
    window.fill(RED_COLOR)
    game_over_label = LABEL2_FONT.render("GAME OVER!", 1, "black")
    continue_label = LABEL_FONT.render("Click to continue", 1, "white")
    label_height = (HEIGHT / 2) - (game_over_label.get_height() / 2)
    window.blit(game_over_label, (get_middle_screen(game_over_label), label_height - 50))
    window.blit(continue_label, (get_middle_screen(continue_label), label_height + 20))

    pygame.display.flip()

    run = True
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                run = False
                break

def win_closed(window):
    window.fill((14, 28, 61))
    label = LABEL2_FONT.render("Thanks!", 1, "white")
    window.blit(label, (get_middle_screen(label), get_middle_screen_height(label)))
    
    pygame.display.update()

    run = True
    start_time = pygame.time.get_ticks() 
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.MOUSEBUTTONDOWN or event.type == pygame.KEYDOWN:
                quit()
            if pygame.time.get_ticks() - start_time > 5000:  
                quit()

def end_screen(window, elapsed_time, targets_pressed, clicks, misses, mouse_pos):
    game_over()

    window.fill(BG_COLOR)
    accuracy = round((targets_pressed / max(1, clicks)) * 100, 1)

    time_label = LABEL_FONT.render(f"Time: {format_time(elapsed_time)}", 1, "white") 
    hits_label = LABEL_FONT.render(f"Hits: {targets_pressed}", 1, "white")
    misses_label = LABEL_FONT.render(f"Misses: {misses}", 1, "white")
    accuracy_label = LABEL_FONT.render(f"Accuracy: {accuracy}%", 1, "white")

    window.blit(time_label, (get_middle_screen(time_label), 30))
    window.blit(hits_label, (get_middle_screen(time_label), 130))
    window.blit(misses_label, (get_middle_screen(time_label), 230))
    window.blit(accuracy_label, (get_middle_screen(time_label), 330))

    button_width, button_height = 150, 40
    play_button = Button(WIDTH/2 - button_width - 10, 410, button_width, button_height, (0,150,0), (29, 232, 29), "Play Again")
    exit_button = Button(WIDTH/2 + 10, 410, button_width, button_height, (150,0,0), (232, 60, 29), "Exit")

    waiting = True
    while waiting:
        mouse_pos = pygame.mouse.get_pos()  

        window.fill(BG_COLOR)
        window.blit(time_label, (get_middle_screen(time_label), 30))
        window.blit(hits_label, (get_middle_screen(time_label), 130))
        window.blit(misses_label, (get_middle_screen(time_label), 230))
        window.blit(accuracy_label, (get_middle_screen(time_label), 330))

        play_button.draw(window, LABEL_FONT, mouse_pos)
        exit_button.draw(window, LABEL_FONT, mouse_pos)

        pygame.display.flip()
        no_of_play = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.is_clicked(mouse_pos):
                    waiting = False
                    no_of_play += 1
                    main(no_of_play)  
                if exit_button.is_clicked(mouse_pos):
                    win_closed(window)

def main(no_of_play):
    if no_of_play == 0:
        win_opened(window)
    else:
        played_again(window)

    global LIVES
    targets = []
    run = True
    clock = pygame.time.Clock()

    clicks = 0
    misses = 0
    misses_for_life = 0
    target_pressed = 0
    lives = LIVES
    start_time = time.time()    

    pygame.time.set_timer(TARGET_EVENT, TARGET_INCREMENT)

    while run:
        clock.tick(40) 
        clicked = False
        mouse_pos = pygame.mouse.get_pos()
        elapsed_time = max(time.time() - start_time, 0)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                quit()

            if event.type == TARGET_EVENT:
                x = random.randint(TARGET_PADDING, WIDTH - TARGET_PADDING)
                y = random.randint(TOP_BAR_HEIGHT + TARGET_PADDING, HEIGHT - TARGET_PADDING)
                target = Target(x, y)
                targets.append(target)

            if event.type == pygame.MOUSEBUTTONDOWN:
                clicked = True
                clicks += 1

        hit_target = False

        for target in targets:
            target.update()

            if target.size <= 0:
                targets.remove(target)
                misses += 1
                misses_for_life += 1

                if misses_for_life >= 20:
                    lives -= 1
                    misses_for_life = 0

            if clicked and not hit_target and target.collide(*mouse_pos):
                targets.remove(target)
                target_pressed += 1
                hit_target = True

        if clicked and not hit_target:
                lives -= 1
                misses += 1

        if lives <= 0:
            end_screen(window, elapsed_time, target_pressed, clicks, misses, mouse_pos)
        
        draw(window, targets)
        draw_top_bar(window, elapsed_time, target_pressed, lives)
        pygame.display.update()

    pygame.quit() 

if __name__ == '__main__':
    main(no_of_play=0)