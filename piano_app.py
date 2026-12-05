import pygame

from piano import NOTES, sounds

pygame.init()
screen = pygame.display.set_mode((640, 300))
pygame.display.set_caption("Python Piano")
clock = pygame.time.Clock()

WHITE = [key for key in NOTES if "#" not in NOTES[key]]
BLACK = {"w": 0, "e": 1, "t": 3, "z": 4, "u": 5}
held = set()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            key = pygame.key.name(event.key)
            if key in sounds:
                sounds[key].play()
                held.add(key)
        elif event.type == pygame.KEYUP:
            key = pygame.key.name(event.key)
            if key in held:
                sounds[key].fadeout(200)
                held.discard(key)
    
    screen.fill((30, 30, 30))
    for i, key in enumerate(WHITE):
        color = "#4ec9b0" if key in held else "white"
        rect = (20 + i * 75, 20, 70, 260)
        pygame.draw.rect(screen, color, rect)
    for key, i in BLACK.items():
        color = "#4ec9b0" if key in held else "black"
        rect = (70 + i * 75, 20, 45, 160)
        pygame.draw.rect(screen, color, rect)
    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()