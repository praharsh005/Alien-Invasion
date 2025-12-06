import pygame
import random
import sys
from pygame import mixer
import math

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alien Invasion: Ultimate Edition")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
PURPLE = (128, 0, 128)
YELLOW = (255, 255, 0)

# Player (now a triangle)
player_size = 30  # Size of the triangle
player_x = WIDTH // 2
player_y = HEIGHT - player_size - 20
player_speed = 5
lives = 3

# Bullets
bullets = []
bullet_radius = 5  # Now using circles for bullets
bullet_speed = 7

# Aliens (now triangles)
aliens = []
alien_size = 25  # Size of alien triangles
alien_base_speed = 2
alien_speed_increase = 0.1
alien_spawn_rate = 30
alien_spawn_counter = 0

# Power-ups (now circles)
powerups = []
powerup_radius = 10  # Size of power-up circles
powerup_speed = 3
powerup_spawn_rate = 200
powerup_spawn_counter = 0

# Shooting modes
FIRE_MODES = ["single", "double", "triple"]
current_fire_mode = "single"
fire_mode_timer = 0
fire_mode_duration = 500  # 5 seconds (in frames)

# Score
score = 0
font = pygame.font.SysFont('Arial', 24)
title_font = pygame.font.SysFont('Arial', 48)

# Game states
MENU = 0
PLAYING = 1
GAME_OVER = 2
game_state = MENU

def draw_player(x, y, size):
    # Draw a triangle pointing upwards
    points = [
        (x, y - size),           # Top point
        (x - size, y + size),     # Bottom left
        (x + size, y + size)      # Bottom right
    ]
    pygame.draw.polygon(screen, GREEN, points)

def draw_bullet(x, y, radius):
    pygame.draw.circle(screen, WHITE, (x, y), radius)

def draw_alien(x, y, size):
    # Draw a triangle pointing downwards
    points = [
        (x, y + size),           # Bottom point
        (x - size, y - size),     # Top left
        (x + size, y - size)      # Top right
    ]
    pygame.draw.polygon(screen, RED, points)

def draw_powerup(x, y, radius):
    pygame.draw.circle(screen, BLUE, (x, y), radius)

def show_score():
    score_text = font.render(f"Score: {score}", True, WHITE)
    fire_mode_text = font.render(f"Fire Mode: {current_fire_mode}", True, WHITE)
    lives_text = font.render(f"Lives: {lives}", True, WHITE)
    screen.blit(score_text, (10, 10))
    screen.blit(fire_mode_text, (10, 50))
    screen.blit(lives_text, (10, 90))

def draw_menu():
    screen.fill(BLACK)
    title = title_font.render("ALIEN INVASION", True, GREEN)
    start_text = font.render("Press ENTER to Start", True, WHITE)

    screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//4))
    screen.blit(start_text, (WIDTH//2 - start_text.get_width()//2, HEIGHT//2))

def draw_game_over():
    screen.fill(BLACK)
    game_over_text = title_font.render("GAME OVER", True, RED)
    score_text = font.render(f"Final Score: {score}", True, WHITE)
    restart_text = font.render("Press R to Restart", True, WHITE)
    menu_text = font.render("Press ESC for Menu", True, WHITE)

    screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//4))
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 50))
    screen.blit(menu_text, (WIDTH//2 - menu_text.get_width()//2, HEIGHT//2 + 100))

def reset_game():
    global player_x, player_y, bullets, aliens, powerups, score, current_fire_mode, fire_mode_timer, alien_spawn_counter, powerup_spawn_counter, lives
    player_x = WIDTH // 2
    player_y = HEIGHT - player_size - 20
    bullets = []
    aliens = []
    powerups = []
    score = 0
    lives = 3
    current_fire_mode = "single"
    fire_mode_timer = 0
    alien_spawn_counter = 0
    powerup_spawn_counter = 0

def spawn_bullets():
    if current_fire_mode == "single":
        bullets.append([player_x, player_y - player_size])
    elif current_fire_mode == "double":
        bullets.append([player_x - 15, player_y - player_size])
        bullets.append([player_x + 15, player_y - player_size])
    elif current_fire_mode == "triple":
        bullets.append([player_x - 30, player_y - player_size])
        bullets.append([player_x, player_y - player_size])
        bullets.append([player_x + 30, player_y - player_size])

def spawn_alien():
    x = random.randint(alien_size, WIDTH - alien_size)
    y = -alien_size
    speed = alien_base_speed + (score * alien_speed_increase / 100)
    aliens.append([x, y, speed])

def spawn_powerup():
    x = random.randint(powerup_radius, WIDTH - powerup_radius)
    y = -powerup_radius
    powerups.append([x, y])

def check_collisions():
    global score, current_fire_mode, fire_mode_timer, lives, game_state

    # Bullet-alien collisions
    for bullet in bullets[:]:
        for alien in aliens[:]:
            # Simple distance-based collision for circles and triangles
            distance = math.sqrt((bullet[0] - alien[0])**2 + (bullet[1] - alien[1])**2)
            if distance < bullet_radius + alien_size:
                if bullet in bullets:
                    bullets.remove(bullet)
                if alien in aliens:
                    aliens.remove(alien)
                score += 10

    # Player-alien collisions
    for alien in aliens[:]:
        distance = math.sqrt((player_x - alien[0])**2 + (player_y - alien[1])**2)
        if distance < player_size + alien_size:
            aliens.remove(alien)
            lives -= 1
            if lives <= 0:
                game_state = GAME_OVER
            else:
                pygame.time.delay(500)

    # Player-powerup collisions
    for powerup in powerups[:]:
        distance = math.sqrt((player_x - powerup[0])**2 + (player_y - powerup[1])**2)
        if distance < player_size + powerup_radius:
            powerups.remove(powerup)
            available_modes = [m for m in FIRE_MODES if m != current_fire_mode]
            if available_modes:
                current_fire_mode = random.choice(available_modes)
            fire_mode_timer = fire_mode_duration

# Main game loop
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_state == MENU:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    reset_game()
                    game_state = PLAYING

        elif game_state == PLAYING:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    spawn_bullets()

        elif game_state == GAME_OVER:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset_game()
                    game_state = PLAYING
                elif event.key == pygame.K_ESCAPE:
                    reset_game()
                    game_state = MENU

    if game_state == PLAYING:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > player_size:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < WIDTH - player_size:
            player_x += player_speed

        for bullet in bullets[:]:
            bullet[1] -= bullet_speed
            if bullet[1] < 0:
                bullets.remove(bullet)

        alien_spawn_counter += 1
        if alien_spawn_counter >= alien_spawn_rate:
            spawn_alien()
            alien_spawn_counter = 0

        for alien in aliens[:]:
            alien[1] += alien[2]
            if alien[1] > HEIGHT + alien_size:
                aliens.remove(alien)

        powerup_spawn_counter += 1
        if powerup_spawn_counter >= powerup_spawn_rate:
            spawn_powerup()
            powerup_spawn_counter = 0

        for powerup in powerups[:]:
            powerup[1] += powerup_speed
            if powerup[1] > HEIGHT + powerup_radius:
                powerups.remove(powerup)

        if fire_mode_timer > 0:
            fire_mode_timer -= 1
            if fire_mode_timer == 0:
                current_fire_mode = "single"

        check_collisions()

    screen.fill(BLACK)

    if game_state == MENU:
        draw_menu()
    elif game_state == PLAYING:
        draw_player(player_x, player_y, player_size)
        for bullet in bullets:
            draw_bullet(bullet[0], bullet[1], bullet_radius)
        for alien in aliens:
            draw_alien(alien[0], alien[1], alien_size)
        for powerup in powerups:
            draw_powerup(powerup[0], powerup[1], powerup_radius)
        show_score()
    elif game_state == GAME_OVER:
        draw_game_over()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()