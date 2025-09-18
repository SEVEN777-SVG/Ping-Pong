import pygame
pygame.font.init()

class Sprite:
    def __init__(self, positions, dimensions, image_path):
        self.x, self.y = positions
        self.width, self.height = dimensions
        self.image_path = image_path
        self.rect = pygame.Rect(self.x - self.width/2, self.y - self.height/2, self.width, self.height)
        self.image = pygame.image.load(image_path)
    
    def draw(self, surface):
        scaled_image = pygame.transform.scale(self.image, (self.width, self.height))
        surface.blit(scaled_image, (self.x - self.width/2, self.y - self.height/2))
        self.rect = pygame.Rect(self.x - self.width/2, self.y - self.height/2, self.width, self.height)
    
    def controls(self, speed, isEnemy):
        keys = pygame.key.get_pressed()

        if not isEnemy:
            if keys[pygame.K_w]:
                self.y -= speed
            if keys[pygame.K_s]:
                self.y += speed
        else:
            if keys[pygame.K_UP]:
                self.y -= speed
            if keys[pygame.K_DOWN]:
                self.y += speed
    
    def check_collision(self, other_rect):
        return self.rect.colliderect(other_rect)

class Ball(Sprite):
    def __init__(self, positions, dimensions, image_path, move_vectors):
        super().__init__(positions, dimensions, image_path)
        self.x_vel, self.y_vel = move_vectors

    def update(self):
        self.x += self.x_vel
        self.y += self.y_vel

    def inverse_velocity(self):
        self.x_vel *= -1
        self.y_vel *= -1

class Game:
    def __init__(self, dimensions, fps, title):
        self.width, self.height = dimensions
        self.center_x_position = self.width/2
        self.center_y_position = self.height/2
        self.fps = fps
        self.title = title
        self.window = None
        self.clock = None
        self.font = pygame.font.SysFont("Arial", 30)
        self.big_font = pygame.font.SysFont("Arial", 70)

        self.score = 0
    
    def run(self):
        pygame.init

        self.window = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()
        pygame.display.set_caption(self.title)

        player = Sprite([30, self.center_y_position], [40,100], "Racket.png")
        enemy = Sprite([self.width-30, self.center_y_position], [40,100], "Racket.png")
        ball = Ball([self.center_x_position, self.center_y_position], [25,25], "Ball.png", [-3, -3])

        lose_text = self.big_font.render("YOU LOST!!", True, (255,0,0))
        win_text = self.big_font.render("YOU WON!!!", True, (255,255,0))

        running = True
        while running:
            score_text = self.font.render(f"Score: {self.score}", True, (255,255,255))

            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    running = False
            
            self.window.fill([127,127,255])
            player.draw(self.window)
            player.controls(6, False)

            enemy.draw(self.window)
            enemy.controls(6, True)

            ball.draw(self.window)
            ball.update()

            self.window.blit(score_text, (0,0))
            
            if ball.check_collision(player.rect) or ball.check_collision(enemy.rect):
                ball.inverse_velocity()
                ball.x += ball.x_vel * 2
                ball.y += ball.y_vel * 2
            
            if ball.check_collision(player.rect):
                self.score += 1
            
            if ball.x <= 0:
                self.window.blit(lose_text, (self.center_x_position - 140, self.center_y_position - 30))
                pygame.display.update()
                pygame.time.delay(1500)
                running = False
            
            if ball.x >= self.width - 30:
                self.window.blit(win_text, (self.center_x_position - 150, self.center_y_position - 30))
                pygame.display.update()
                pygame.time.delay(1500)
                running = False

            pygame.display.flip()
            self.clock.tick(self.fps)
            pygame.display.set_caption(f"{self.title} - FPS: {self.clock.get_fps()}")
        
        pygame.quit()

if __name__ == "__main__":
    game = Game([600, 600], 60, "Ping Pong")
    game.run()