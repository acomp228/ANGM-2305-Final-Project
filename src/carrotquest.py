import pygame
import sys
import itertools

game_over = False
win_game = False
collected = 0
walkable_rects = []

class Character(pygame.sprite.Sprite):

    def __init__(self, pos=(425, 930), size=50):
        super().__init__()
        self.pos = pos
        self.size = size
        self.color = pygame.Color(255, 255, 0)
        self.surface = self.update_surface()
        loaded_img = pygame.image.load("rabbit.png")
        loaded_img = pygame.transform.scale(loaded_img, (50, 50))
        img_rect = loaded_img.get_rect(center=(size// 2, size // 2))
        self.surface.blit(loaded_img, img_rect)
        self.rect = self.surface.get_rect(topleft=(425, 930))
        self.prev_pos = self.rect.center

    def update_surface(self):
        surf = pygame.Surface((self.size, self.size))
        surf.fill((0, 150, 0))
        return surf

    def draw(self, surface):
        surface.blit(self.surface, self.rect)

    def _update_pos_right(self, surface, targets, collectibles):
        global walkable_rects
        self.prev_pos = self.rect.center
        self.rect.x += 100
        if self.rect.collidelist(walkable_rects) == -1:
            self.rect.x -= 100
            return False
        surface.blit(self.surface, self.rect)
        for target in targets:
            expanded_rect = target.rect.inflate(self.rect.width, self.rect.height)
            if expanded_rect.clipline(self.prev_pos, self.rect.center):
                global game_over
                game_over = True
        pick_up = pygame.sprite.spritecollide(self, collectibles, dokill=True)
        for object in pick_up:
            print("Picked up!")
            global collected
            collected += 1
            print(str(collected))
            game_won()
        return True
        

    def _update_pos_up(self,surface, targets, collectibles):
        global walkable_rects
        self.prev_pos = self.rect.center
        self.rect.y -= 100
        if self.rect.collidelist(walkable_rects) == -1:
            self.rect.y += 100
            return False
        surface.blit(self.surface, self.rect)
        for target in targets:
            expanded_rect = target.rect.inflate(self.rect.width, self.rect.height)
            if expanded_rect.clipline(self.prev_pos, self.rect.center):
                global game_over
                game_over = True
        pick_up = pygame.sprite.spritecollide(self, collectibles, dokill=True)
        for object in pick_up:
            print("Picked up!")
            global collected
            collected += 1
            print(str(collected))
            game_won()
        return True
    

    def _update_pos_left(self, surface, targets, collectibles):
        global walkable_rects
        self.prev_pos = self.rect.center
        self.rect.x -= 100
        if self.rect.collidelist(walkable_rects) == -1:
            self.rect.x += 100
            return False
        surface.blit(self.surface, self.rect)
        for target in targets:
            expanded_rect = target.rect.inflate(self.rect.width, self.rect.height)
            if expanded_rect.clipline(self.prev_pos, self.rect.center):
                global game_over
                game_over = True
        pick_up = pygame.sprite.spritecollide(self, collectibles, dokill=True)
        for object in pick_up:
            print("Picked up!")
            global collected
            collected += 1
            print(str(collected))
            game_won()
        return True


    def _update_pos_down(self, surface, targets, collectibles):
        global walkable_rects
        self.prev_pos = self.rect.center
        self.rect.y += 100
        if self.rect.collidelist(walkable_rects) == -1:
            self.rect.y -= 100
            return False
        surface.blit(self.surface, self.rect)
        for target in targets:
            expanded_rect = target.rect.inflate(self.rect.width, self.rect.height)
            if expanded_rect.clipline(self.prev_pos, self.rect.center):
                global game_over
                game_over = True
        pick_up = pygame.sprite.spritecollide(self, collectibles, dokill=True)
        for object in pick_up:
            print("Picked up!")
            global collected
            collected += 1
            print(str(collected))
            game_won()
        return True



class Enemy(pygame.sprite.Sprite):

    def __init__(self, pos=(0,0), size=50):
        super().__init__()
        self.pos = pos
        self.size = size
        self.color = pygame.Color(255, 0, 0)
        self.surface = self.update_surface()
        loaded_img = pygame.image.load("fox.png")
        loaded_img = pygame.transform.scale(loaded_img, (50, 50))
        img_rect = loaded_img.get_rect(center=(size// 2, size // 2))
        self.surface.blit(loaded_img, img_rect)
        self.rect = self.surface.get_rect(topleft=(pos))

    def update_surface(self):
        surf = pygame.Surface((self.size, self.size))
        surf.fill((0, 150, 0))
        return surf
    
    def draw(self, surface):
        surface.blit(self.surface, self.rect)

    def update_position(self, pos, surface):
        self.rect = self.surface.get_rect(topleft=(pos))
        surface.blit(self.surface, self.rect)



class EnemyMovement():
    def __init__(self, path):
        self.cycler = itertools.cycle(path)

    def get_next_path(self):
        return next(self.cycler)

class Collectible(pygame.sprite.Sprite):
    def __init__(self, pos=(0, 0), size=50):
        super().__init__()
        self.pos = pos
        self.size = size
        self.color = pygame.Color(0, 150, 0)
        self.image = self.update_surface()
        loaded_img = pygame.image.load("carrot.png")
        loaded_img = pygame.transform.scale(loaded_img, (50, 50))
        img_rect = loaded_img.get_rect(center=(size// 2, size // 2))
        self.image.blit(loaded_img, img_rect)
        self.rect = self.image.get_rect(topleft=(pos))

    def update_surface(self):
        surf = pygame.Surface((self.size, self.size))
        surf.fill(self.color)
        return surf

    def draw(self, surface):
        surface.blit(self.image, self.rect)

    def change_color(self):
        self.image.fill(pygame.Color(0, 150, 0))

    
def create_level_geo(screen):
    black = pygame.Color(0, 0, 0)
    white = pygame.Color(255, 255, 255)
    green = pygame.Color(0, 150, 0)
    screen.fill(black)
    surf1 = pygame.Surface((200, 400))
    surf1.fill(green)
    surf1_rect = surf1.get_rect(topleft=(400, 600))
    surf2 = pygame.Surface((100, 200))
    surf2.fill(green)
    surf2_rect1 = surf2.get_rect(topleft=(300, 600))
    surf2_rect2 = surf2.get_rect(topleft=(600, 600))
    surf3 = pygame.Surface((100, 500))
    surf3.fill(green)
    surf3_rect1 = surf3.get_rect(topleft=(200, 200))
    surf3_rect2 = surf3.get_rect(topleft=(700, 200))
    surf4 = pygame.Surface((100, 300))
    surf4.fill(green)
    surf4_rect1 = surf4.get_rect(topleft=(100, 300))
    surf4_rect2 = surf4.get_rect(topleft=(800, 300))
    surf5 = pygame.Surface((400, 200))
    surf5.fill(green)
    surf5_rect = surf5.get_rect(topleft=(300, 100))
    global walkable_rects
    walkable_rects = [surf1_rect, surf2_rect1, surf2_rect2, surf3_rect1, surf3_rect2, surf4_rect1,
                      surf4_rect2, surf5_rect]
    screen.blit(surf1, surf1_rect)
    screen.blit(surf2, surf2_rect1)
    screen.blit(surf2, surf2_rect2)
    screen.blit(surf3, surf3_rect1)
    screen.blit(surf3, surf3_rect2)
    screen.blit(surf4, surf4_rect1)
    screen.blit(surf4, surf4_rect2)
    screen.blit(surf5, surf5_rect)
    for x in range(0, 1000, 100):
        pygame.draw.line(screen, white, (x, 0), (x, 1000), 1)
    for y in range(0, 1000, 100):
        pygame.draw.line(screen, white, (0, y), (1000, y), 1)


def game_won():
    global collected, win_game
    if collected == 3:
        win_game = True


def main():
    # Initialize pygame
    pygame.init()
    pygame.font.init()
    pygame.display.set_caption("Carrot Quest")
    resolution = ((1000, 1000))
    global screen
    screen = pygame.display.set_mode(resolution)
    character = Character()
    enemy1 = Enemy((225, 625))
    path1 = [(225, 525), (225, 425), (225, 325), (225, 425), (225, 525), (225, 625)]
    enemypath1 = EnemyMovement(path1)
    enemy2 = Enemy((225, 225))
    path2 = [(325, 225), (425, 225), (525, 225), (625, 225), (725, 225), (625, 225),
             (525, 225), (425, 225), (325, 225), (225, 225)]
    enemypath2 = EnemyMovement(path2)
    enemy3 = Enemy((725, 325))
    path3 = [(725, 425), (725, 525), (725, 625), (725, 525), (725, 425), (725, 325)]
    enemypath3 = EnemyMovement(path3)
    enemies = [enemy1, enemy2, enemy3]
    collectible1 = Collectible((125, 425))
    collectible2 = Collectible((425, 125))
    collectible3 = Collectible((825, 425))
    collectibles = pygame.sprite.Group()
    collectibles.add(collectible1, collectible2, collectible3)
    # Set up clock
    clock = pygame.time.Clock()
    dt = 0
    # Set resolution & create screen
    # Start event loop
    global game_over
    global win_game
    global collected
    running = True
    while running:
        # Define key press behavior
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    if character._update_pos_right(screen, enemies, collectibles):
                        new_pos = enemypath1.get_next_path()
                        enemy1.update_position(new_pos, screen)
                        new_pos1 = enemypath2.get_next_path()
                        enemy2.update_position(new_pos1, screen)
                        new_pos2 = enemypath3.get_next_path()
                        enemy3.update_position(new_pos2, screen)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    if character._update_pos_up(screen, enemies, collectibles):
                        new_pos = enemypath1.get_next_path()
                        enemy1.update_position(new_pos, screen)
                        new_pos1 = enemypath2.get_next_path()
                        enemy2.update_position(new_pos1, screen)
                        new_pos2 = enemypath3.get_next_path()
                        enemy3.update_position(new_pos2, screen)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    if character._update_pos_left(screen, enemies, collectibles):
                        new_pos = enemypath1.get_next_path()
                        enemy1.update_position(new_pos, screen)
                        new_pos1 = enemypath2.get_next_path()
                        enemy2.update_position(new_pos1, screen)
                        new_pos2 = enemypath3.get_next_path()
                        enemy3.update_position(new_pos2, screen)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    if character._update_pos_down(screen, enemies, collectibles):
                        new_pos = enemypath1.get_next_path()
                        enemy1.update_position(new_pos, screen)
                        new_pos1 = enemypath2.get_next_path()
                        enemy2.update_position(new_pos1, screen)
                        new_pos2 = enemypath3.get_next_path()
                        enemy3.update_position(new_pos2, screen)
        # Fill screen & draw appropriate level geo
        create_level_geo(screen)
        character.draw(screen)
        enemy1.draw(screen)
        enemy2.draw(screen)
        enemy3.draw(screen)
        collectibles.draw(screen)
        if game_over == True:
            font_1 = pygame.font.SysFont("Arial", 200)
            text = font_1.render("You Lose", True, (255, 255, 255))
            screen.blit(text, (200, 200))
            pygame.display.flip()
            pygame.time.wait(3000)
            pygame.event.clear()
            character = Character()
            character.rect.topleft = (425, 930)
            enemies.clear()
            enemy1 = Enemy((225, 625))
            enemypath1 = EnemyMovement(path1)
            enemy2 = Enemy((225, 225))
            enemypath2 = EnemyMovement(path2)
            enemy3 = Enemy((725, 325))
            enemypath3 = EnemyMovement(path3)
            enemies = [enemy1, enemy2, enemy3]
            collectibles.empty()
            collectible1 = Collectible((125, 425))
            collectible2 = Collectible((425, 125))
            collectible3 = Collectible((825, 425))
            collectibles.add(collectible1, collectible2, collectible3)
            collected = 0
            game_over = False
        if win_game == True:
            font_1 = pygame.font.SysFont("Arial", 200)
            text = font_1.render("You Win", True, (255, 255, 255))
            screen.blit(text, (200, 200))
            pygame.display.flip()
            pygame.time.wait(3000)
            pygame.event.clear()
            character = Character()
            character.rect.topleft = (425, 930)
            enemies.clear()
            enemy1 = Enemy((225, 625))
            enemypath1 = EnemyMovement(path1)
            enemy2 = Enemy((225, 225))
            enemypath2 = EnemyMovement(path2)
            enemy3 = Enemy((725, 325))
            enemypath3 = EnemyMovement(path3)
            enemies = [enemy1, enemy2, enemy3]
            collectibles.empty()
            collectible1 = Collectible((125, 425))
            collectible2 = Collectible((425, 125))
            collectible3 = Collectible((825, 425))
            collectibles.add(collectible1, collectible2, collectible3)
            collected = 0
            win_game = False
        # Flip displays
        pygame.display.flip()
        # Have clock tick
        clock.tick(12)
    # Quit pygame after event loop is set to false
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
    