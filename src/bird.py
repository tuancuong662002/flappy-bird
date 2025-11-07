
import pygame

class Bird:
    """
    Represents the bird in the Flappy Bird game.
    Handles movement, animation, and drawing of the bird.
    """
    IMGS = []  # Placeholder for bird images
    MAX_ROTATION = 25
    ROT_VEL = 20
    ANIMATION_TIME = 5

    def __init__(self, x, y):
        """
        Initialize the bird object.
        :param x: starting x position
        :param y: starting y position
        """
        self.x = x
        self.y = y
        self.tilt = 0
        self.tick_count = 0
        self.vel = 0
        self.height = self.y
        self.img_count = 0
        self.img = self.IMGS[0] if self.IMGS else None

    def flap(self):
        """
        Makes the bird flap, applying an upward velocity.
        """
        self.vel = -10.5
        self.tick_count = 0
        self.height = self.y

    def move(self):
        """
        Updates the bird's position based on gravity and velocity.
        """
        self.tick_count += 1

        # Calculate displacement using physics equation: d = v*t + 0.5*a*t^2
        displacement = self.vel * self.tick_count + 0.5 * 3 * self.tick_count ** 2

        # Terminal velocity
        if displacement >= 16:
            displacement = 16

        if displacement < 0:
            displacement -= 2

        self.y = self.y + displacement

        # Tilt the bird
        if displacement < 0 or self.y < self.height + 50:
            if self.tilt < self.MAX_ROTATION:
                self.tilt = self.MAX_ROTATION
        else:
            if self.tilt > -90:
                self.tilt -= self.ROT_VEL

    def draw(self, win):
        """
        Draw the bird on the window.
        :param win: the pygame window or surface
        """
        self.img_count += 1

        # Bird animation
        if self.img_count < self.ANIMATION_TIME:
            self.img = self.IMGS[0]
        elif self.img_count < self.ANIMATION_TIME * 2:
            self.img = self.IMGS[1]
        elif self.img_count < self.ANIMATION_TIME * 3:
            self.img = self.IMGS[2]
        elif self.img_count < self.ANIMATION_TIME * 4:
            self.img = self.IMGS[1]
        elif self.img_count == self.ANIMATION_TIME * 4 + 1:
            self.img = self.IMGS[0]
            self.img_count = 0
        
        if not self.IMGS:
            # Draw a placeholder rectangle if no images are loaded
            pygame.draw.rect(win, (255, 255, 0), (self.x, self.y, 34, 24))
            return

        if self.tilt <= -80:
            self.img = self.IMGS[1]
            self.img_count = self.ANIMATION_TIME * 2

        # Rotate the bird image
        rotated_image = pygame.transform.rotate(self.img, self.tilt)
        new_rect = rotated_image.get_rect(center=self.img.get_rect(topleft=(self.x, self.y)).center)
        win.blit(rotated_image, new_rect.topleft)

    def get_mask(self):
        """
        Gets the mask for the current image of the bird for collision detection.
        """
        if not self.IMGS:
            # Create a mask for the placeholder rectangle
            mask = pygame.mask.Mask((34, 24))
            mask.fill()
            return mask
        return pygame.mask.from_surface(self.img)
