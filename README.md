
# Flappy Bird with Pygbag

This is a version of Flappy Bird that can be played directly in a web browser, created using Pygame and Pygbag.

## How to Run Locally

1.  **Install dependencies:**

    ```bash
    pip install pygame
    ```

2.  **Run the game:**

    ```bash
    python main.py
    ```

## How to Build for the Web

1.  **Install Pygbag:**

    ```bash
    pip install pygbag
    ```

2.  **Build the game:**

    ```bash
    pygbag main.py
    ```

    This will create a `build/web` directory containing the web version of the game.

## How to Deploy to the Web

Once you have the `build/web` directory, you can deploy it to any static web hosting service. Here are a couple of options:

### itch.io

1.  **Zip the `build/web` directory:** Create a zip file containing all the files and folders inside the `build/web` directory.
2.  **Upload to itch.io:**
    *   Go to your itch.io dashboard and click on "Create new project".
    *   Fill in the project details.
    *   For "Kind of project", select "HTML".
    *   Upload the zip file you created.
    *   Under "Frame options", select "This file will be played in the browser".
    *   Save and view your page.

### GitHub Pages

1.  **Create a new GitHub repository:** Create a new public repository on GitHub.
2.  **Push the `build/web` contents:** Push the contents of the `build/web` directory to the `main` branch of your new repository.
3.  **Enable GitHub Pages:**
    *   Go to your repository's settings.
    *   Go to the "Pages" section.
    *   Under "Source", select the `main` branch and the `/root` directory.
    *   Click "Save".

Your game will be available at `https://<your-username>.github.io/<your-repository-name>/`.
