import pytest
import pygame
import AlienInvasion  # Imports the specific module to access global variables like AlienInvasion.score

# Setup a mock pygame display for testing drawing functions
@pytest.fixture(scope="module")
def pygame_setup():
    pygame.init()
    pygame.display.set_mode((800, 600))
    yield
    pygame.quit()

def test_draw_player(pygame_setup):
    """Test that draw_player correctly draws a triangle"""
    try:
        # Test drawing at different positions
        AlienInvasion.draw_player(400, 500, 30)  # Center
        AlienInvasion.draw_player(50, 500, 30)   # Left side
        AlienInvasion.draw_player(750, 500, 30)  # Right side
    except Exception as e:
        pytest.fail(f"draw_player failed with error: {str(e)}")

def test_draw_alien(pygame_setup):
    """Test that draw_alien correctly draws a triangle"""
    try:
        # Test drawing at different positions
        AlienInvasion.draw_alien(400, 100, 25)  # Center
        AlienInvasion.draw_alien(50, 100, 25)   # Left side
        AlienInvasion.draw_alien(750, 100, 25)  # Right side
    except Exception as e:
        pytest.fail(f"draw_alien failed with error: {str(e)}")

def test_check_collisions():
    """Test the collision detection logic"""
    
    # SETUP: Manually set the variables INSIDE the AlienInvasion module
    # We must reset these before every assertion to ensure a clean state
    AlienInvasion.player_x = 400
    AlienInvasion.player_y = 500
    AlienInvasion.player_size = 30
    AlienInvasion.bullet_radius = 5
    AlienInvasion.alien_size = 25
    AlienInvasion.powerup_radius = 10
    AlienInvasion.lives = 3
    AlienInvasion.score = 0
    
    # --- Test 1: Bullet-Alien Collision ---
    AlienInvasion.bullets = [[400, 100]]     # Bullet at (400, 100)
    AlienInvasion.aliens = [[400, 100, 2]]   # Alien at (400, 100)
    
    AlienInvasion.check_collisions()
    
    assert AlienInvasion.score == 10, "Score should increase by 10 when bullet hits alien"
    assert len(AlienInvasion.bullets) == 0, "Bullet should be removed after collision"
    assert len(AlienInvasion.aliens) == 0, "Alien should be removed after collision"

    # --- Test 2: Player-Alien Collision ---
    AlienInvasion.aliens = [[400, 500, 2]]  # Alien hits player at (400, 500)
    AlienInvasion.lives = 3                 # Reset lives
    
    AlienInvasion.check_collisions()
    
    assert AlienInvasion.lives == 2, "Lives should decrease by 1 when player hits alien"
    assert len(AlienInvasion.aliens) == 0, "Alien should be removed after collision"

    # --- Test 3: Powerup Collection ---
    AlienInvasion.powerups = [[400, 500]]   # Powerup hits player at (400, 500)
    AlienInvasion.current_fire_mode = "single"
    
    AlienInvasion.check_collisions()
    
    assert AlienInvasion.current_fire_mode in ["double", "triple"], "Fire mode should change after collecting powerup"
    assert len(AlienInvasion.powerups) == 0, "Powerup should be removed after collection"