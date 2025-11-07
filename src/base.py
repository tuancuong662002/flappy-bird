
import pygame

class Base:
    """
    Represents the scrolling ground of the game.
    """
    VEL = 5
    WIDTH = 0 # Placeholder for image width
    IMG = None # Placeholder for base image

    def __init__(self, y):
        """
        Initialize the ground object.
        :param y: y position of the ground
        """
        self.y = y
        self.x1 = 0
        self.x2 = self.WIDTH

    def move(self):
        """
        Moves the ground to create a scrolling effect.
        """
        self.x1 -= self.VEL
        self.x2 -= self.VEL

        if self.x1 + self.WIDTH < 0:
            self.x1 = self.x2 + self.WIDTH

        if self.x2 + self.WIDTH < 0:
            self.x2 = self.x1 + self.WIDTH

    def draw(self, win):
        """
        Draws the ground.
        :param win: the pygame window or surface
        """
        if self.IMG:
            win.blit(self.IMG, (self.x1, self.y))
            win.blit(self.IMG, (self.x2, self.y))
        else:
            # Draw placeholder rectangles if no images are loaded
            pygame.draw.rect(win, (112, 56, 0), (self.x1, self.y, self.WIDTH, 112))
            pygame.draw.rect(win, (112, 56, 0), (self.x2, self.y, self.WIDTH, 112))
