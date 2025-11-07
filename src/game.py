import pygame
import os
import sys
import asyncio

# Add the parent directory of 'src' to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.bird import Bird
from src.pipe import Pipe
from src.base import Base

class Game:
    """
    The main class for the Flappy Bird game.
    Handles game state, assets, and the main game loop.
    """
    WIN_WIDTH = 500
    WIN_HEIGHT = 800

    def __init__(self):
        """
        Initialize the game and all its components.
        """
        pygame.init()
        pygame.font.init()

        self.win = pygame.display.set_mode((self.WIN_WIDTH, self.WIN_HEIGHT))
        pygame.display.set_caption("Flappy Bird")

        self.score = 0
        self.high_score = self.load_high_score()
        self.font = pygame.font.SysFont("comicsans", 50)
        self.sound_on = True

        self.bg_img = None
        self.bird_imgs = []
        self.pipe_img = None
        self.base_img = None

        self.flap_sound = None
        self.hit_sound = None
        self.point_sound = None

        self.load_assets()

        self.bird = Bird(230, 350)
        self.base = Base(730)
        self.pipes = [Pipe(600)]

    def load_assets(self):
        """
        Loads all the game assets (images and sounds).
        """
        self.bg_img = pygame.transform.scale(pygame.image.load(os.path.join("assets", "background-day.png")).convert(), (self.WIN_WIDTH, self.WIN_HEIGHT))
        self.bird_imgs = [
            pygame.image.load(os.path.join("assets", "yellowbird-downflap.png")),
            pygame.image.load(os.path.join("assets", "yellowbird-midflap.png")),
            pygame.image.load(os.path.join("assets", "yellowbird-upflap.png")),
        ]
        self.pipe_img = pygame.image.load(os.path.join("assets", "pipe-green.png"))
        self.base_img = pygame.image.load(os.path.join("assets", "base.png"))

        self.flap_sound = pygame.mixer.Sound(os.path.join("assets", "wing.ogg"))
        self.hit_sound = pygame.mixer.Sound(os.path.join("assets", "hit.ogg"))
        self.point_sound = pygame.mixer.Sound(os.path.join("assets", "point.ogg"))

        Bird.IMGS = self.bird_imgs
        Pipe.PIPE_IMG = self.pipe_img
        Base.IMG = self.base_img
        Base.WIDTH = self.base_img.get_width()

    def load_high_score(self):
        """
        Loads the high score from the highscore.txt file.
        """
        try:
            with open("highscore.txt", "r") as f:
                return int(f.read())
        except (FileNotFoundError, ValueError):
            return 0

    def save_high_score(self):
        """
        Saves the high score to the highscore.txt file.
        """
        with open("highscore.txt", "w") as f:
            f.write(str(self.high_score))

    def draw_window(self, bird, pipes, base, score, high_score):
        """
        Draws all game elements to the window.
        """
        if self.bg_img:
            self.win.blit(self.bg_img, (0, 0))
        else:
            self.win.fill((0, 191, 255)) # Blue sky placeholder

        for pipe in pipes:
            pipe.draw(self.win)

        base.draw(self.win)
        bird.draw(self.win)

        score_label = self.font.render("Score: " + str(score), 1, (255, 255, 255))
        self.win.blit(score_label, (self.WIN_WIDTH - score_label.get_width() - 15, 10))

        high_score_label = self.font.render("High Score: " + str(high_score), 1, (255, 255, 255))
        self.win.blit(high_score_label, (10, 10))

        pygame.display.update()

    async def show_start_screen(self):
        """
        Displays the start screen.
        """
        self.win.fill((0, 191, 255))
        text = self.font.render("Get Ready", 1, (255, 255, 255))
        text2 = self.font.render("Press SPACE to play", 1, (255, 255, 255))
        self.win.blit(text, (self.WIN_WIDTH/2 - text.get_width()/2, self.WIN_HEIGHT/2 - text.get_height()/2 - 50))
        self.win.blit(text2, (self.WIN_WIDTH/2 - text2.get_width()/2, self.WIN_HEIGHT/2 - text2.get_height()/2 + 50))
        pygame.display.update()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    waiting = False
            await asyncio.sleep(0)

    async def show_game_over_screen(self):
        """
        Displays the game over screen.
        """
        self.win.fill((0, 191, 255))
        text = self.font.render("Game Over", 1, (255, 255, 255))
        score_text = self.font.render(f"Score: {self.score}", 1, (255, 255, 255))
        high_score_text = self.font.render(f"High Score: {self.high_score}", 1, (255, 255, 255))
        restart_text = self.font.render("Press SPACE to play again", 1, (255, 255, 255))

        self.win.blit(text, (self.WIN_WIDTH/2 - text.get_width()/2, self.WIN_HEIGHT/2 - text.get_height()/2 - 100))
        self.win.blit(score_text, (self.WIN_WIDTH/2 - score_text.get_width()/2, self.WIN_HEIGHT/2 - score_text.get_height()/2 - 20))
        self.win.blit(high_score_text, (self.WIN_WIDTH/2 - high_score_text.get_width()/2, self.WIN_HEIGHT/2 - high_score_text.get_height()/2 + 30))
        self.win.blit(restart_text, (self.WIN_WIDTH/2 - restart_text.get_width()/2, self.WIN_HEIGHT/2 - restart_text.get_height()/2 + 100))
        pygame.display.update()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    waiting = False
                    await self.reset_game()
            await asyncio.sleep(0)

    async def reset_game(self):
        """
        Resets the game to its initial state.
        """
        self.score = 0
        self.bird = Bird(230, 350)
        self.pipes = [Pipe(600)]
        await self.run()

    async def run(self):
        """
        The main game loop.
        """
        await self.show_start_screen()
        
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.bird.flap()
                        if self.sound_on and self.flap_sound:
                            self.flap_sound.play()
                    if event.key == pygame.K_m:
                        self.sound_on = not self.sound_on

            self.bird.move()
            self.base.move()

            rem = []
            add_pipe = False
            for pipe in self.pipes:
                pipe.move()
                if pipe.collide(self.bird):
                    if self.sound_on and self.hit_sound:
                        self.hit_sound.play()
                    if self.score > self.high_score:
                        self.high_score = self.score
                        self.save_high_score()
                    await self.show_game_over_screen()

                if pipe.x + (pipe.PIPE_IMG.get_width() if pipe.PIPE_IMG else 52) < 0:
                    rem.append(pipe)

                if not pipe.passed and pipe.x < self.bird.x:
                    pipe.passed = True
                    add_pipe = True

            if add_pipe:
                self.score += 1
                if self.sound_on and self.point_sound:
                    self.point_sound.play()
                self.pipes.append(Pipe(self.WIN_WIDTH))

            for r in rem:
                self.pipes.remove(r)

            if self.bird.y + (self.bird.img.get_height() if self.bird.img else 24) >= 730 or self.bird.y < 0:
                if self.sound_on and self.hit_sound:
                    self.hit_sound.play()
                if self.score > self.high_score:
                    self.high_score = self.score
                    self.save_high_score()
                await self.show_game_over_screen()

            self.draw_window(self.bird, self.pipes, self.base, self.score, self.high_score)
            await asyncio.sleep(1/30)