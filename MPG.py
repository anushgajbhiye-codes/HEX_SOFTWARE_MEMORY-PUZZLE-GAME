import pygame
import random
import time
import sys

# Initialize pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CARD_WIDTH = 100
CARD_HEIGHT = 100
MARGIN = 10
ROWS = 4
COLS = 4
TOTAL_CARDS = ROWS * COLS
TIME_LIMIT = 60  # 60 seconds time limit

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Set up the display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Memory Puzzle Game")

# Font
font = pygame.font.SysFont('Arial', 32)
small_font = pygame.font.SysFont('Arial', 24)

class Card:
    def __init__(self, value, row, col):
        self.value = value
        self.row = row
        self.col = col
        self.revealed = False
        self.matched = False
        self.x = col * (CARD_WIDTH + MARGIN) + MARGIN
        self.y = row * (CARD_HEIGHT + MARGIN) + MARGIN + 50  # Offset for timer
        
    def draw(self):
        if self.matched:
            # Draw matched card (green)
            pygame.draw.rect(screen, GREEN, (self.x, self.y, CARD_WIDTH, CARD_HEIGHT))
            text = font.render(str(self.value), True, BLACK)
            text_rect = text.get_rect(center=(self.x + CARD_WIDTH//2, self.y + CARD_HEIGHT//2))
            screen.blit(text, text_rect)
        elif self.revealed:
            # Draw revealed card
            pygame.draw.rect(screen, WHITE, (self.x, self.y, CARD_WIDTH, CARD_HEIGHT))
            text = font.render(str(self.value), True, BLACK)
            text_rect = text.get_rect(center=(self.x + CARD_WIDTH//2, self.y + CARD_HEIGHT//2))
            screen.blit(text, text_rect)
        else:
            # Draw hidden card
            pygame.draw.rect(screen, BLUE, (self.x, self.y, CARD_WIDTH, CARD_HEIGHT))
            
    def is_clicked(self, pos):
        x, y = pos
        return (self.x <= x <= self.x + CARD_WIDTH and 
                self.y <= y <= self.y + CARD_HEIGHT)

def create_cards():
    # Create pairs of values
    values = list(range(1, TOTAL_CARDS // 2 + 1)) * 2
    random.shuffle(values)
    
    cards = []
    for i in range(ROWS):
        for j in range(COLS):
            index = i * COLS + j
            cards.append(Card(values[index], i, j))
    
    return cards

def draw_timer(time_left):
    timer_text = small_font.render(f"Time Left: {int(time_left)}s", True, BLACK)
    screen.blit(timer_text, (10, 10))

def draw_game_over(message):
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 128))  # Semi-transparent black
    screen.blit(overlay, (0, 0))
    
    game_over_text = font.render(message, True, WHITE)
    restart_text = small_font.render("Press R to restart or Q to quit", True, WHITE)
    
    text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 30))
    restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 30))
    
    screen.blit(game_over_text, text_rect)
    screen.blit(restart_text, restart_rect)

def main():
    cards = create_cards()
    start_time = time.time()
    selected_cards = []
    game_over = False
    won = False
    
    while True:
        current_time = time.time()
        time_left = TIME_LIMIT - (current_time - start_time)
        
        if time_left <= 0 and not game_over:
            game_over = True
            won = False
        
        # Check if all cards are matched
        if all(card.matched for card in cards) and not game_over:
            game_over = True
            won = True
        
        screen.fill(GRAY)
        
        # Draw cards
        for card in cards:
            card.draw()
        
        # Draw timer
        draw_timer(time_left)
        
        # Draw game over screen if needed
        if game_over:
            if won:
                draw_game_over("Congratulations! You won!")
            else:
                draw_game_over("Time's up! Game Over!")
        
        pygame.display.flip()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
                if event.key == pygame.K_r and game_over:
                    # Restart the game
                    return main()
            
            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                pos = pygame.mouse.get_pos()
                
                for card in cards:
                    if card.is_clicked(pos) and not card.revealed and not card.matched:
                        card.revealed = True
                        selected_cards.append(card)
                        
                        # Check for a match when two cards are selected
                        if len(selected_cards) == 2:
                            pygame.display.flip()  # Update display to show both cards
                            pygame.time.wait(500)  # Pause to let player see the cards
                            
                            if selected_cards[0].value == selected_cards[1].value:
                                # Match found
                                selected_cards[0].matched = True
                                selected_cards[1].matched = True
                            else:
                                # No match, hide the cards
                                selected_cards[0].revealed = False
                                selected_cards[1].revealed = False
                            
                            selected_cards = []

if __name__ == "__main__":
    main()