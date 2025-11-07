
import pygame
import random

class Pipe:
    """
    Represents a pipe obstacle in the game.
    Handles movement, drawing, and collision detection.
    """
    PIPE_IMG = None # Placeholder for pipe image
    GAP = 200
    VEL = 5

    def __init__(self, x):
        """
        Initialize the pipe object.
        :param x: starting x position
        """
        self.x = x
        self.height = 0
        self.gap = 100  # initial gap

        self.top = 0
        self.bottom = 0
        self.PIPE_TOP = None
        self.PIPE_BOTTOM = None

        self.passed = False
        self.set_height()

    def set_height(self):
        """
        Sets the height of the pipe from the top of the screen.
        """
        self.height = random.randrange(50, 450)
        self.top = self.height - (self.PIPE_IMG.get_height() if self.PIPE_IMG else 500)
        self.bottom = self.height + self.GAP

    def move(self):
        """
        Moves the pipe to the left.
        """
        self.x -= self.VEL

    def draw(self, win):
        """
        Draws both the top and bottom of the pipe.
        :param win: the pygame window or surface
        """
        if self.PIPE_IMG:
            # Flip the pipe image for the top pipe
            self.PIPE_TOP = pygame.transform.flip(self.PIPE_IMG, False, True)
            win.blit(self.PIPE_TOP, (self.x, self.top))
            win.blit(self.PIPE_IMG, (self.x, self.bottom))
        else:
            # Draw placeholder rectangles if no images are loaded
            pygame.draw.rect(win, (0, 255, 0), (self.x, self.top, 52, 500))
            pygame.draw.rect(win, (0, 255, 0), (self.x, self.bottom, 52, 500))


    def collide(self, bird):
        """
        Checks if the bird is colliding with the pipe.
        :param bird: Bird object
        :return: True if colliding, False otherwise
        """
        bird_mask = bird.get_mask()
        top_mask = pygame.mask.from_surface(self.PIPE_TOP) if self.PIPE_TOP else self.get_mask()[0]
        bottom_mask = pygame.mask.from_surface(self.PIPE_IMG) if self.PIPE_IMG else self.get_mask()[1]

        top_offset = (self.x - bird.x, self.top - round(bird.y))
        bottom_offset = (self.x - bird.x, self.bottom - round(bird.y))

        b_point = bird_mask.overlap(bottom_mask, bottom_offset)
        t_point = bird_mask.overlap(top_mask, top_offset)

        if t_point or b_point:
            return True

        return False
    
    def get_mask(self):
        """
        Gets the mask for the pipe for collision detection.
        """
        if self.PIPE_IMG:
            top_mask = pygame.mask.from_surface(pygame.transform.flip(self.PIPE_IMG, False, True))
            bottom_mask = pygame.mask.from_surface(self.PIPE_IMG)
            return [top_mask, bottom_mask]
        else:
            mask = pygame.mask.Mask((52, 500))
            mask.fill()
            return [mask, mask]
