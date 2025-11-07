import sys
import os
import asyncio

# Add the project root directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))

from src.game import Game

async def main():
    # Check if pygame is installed
    try:
        import pygame
    except ImportError:
        print("Pygame is not installed. Please install it by running: pip install pygame")
        sys.exit()

    game = Game()
    await game.run()

if __name__ == "__main__":
    asyncio.run(main())