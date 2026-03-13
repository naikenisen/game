import pygame

#pygame setup
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Jeux des EV")
clock = pygame.time.Clock()
running = True

dt = 0 #représente le temps
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2) #position du joueur

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill("blue")

    pygame.draw.circle(screen, "silver", player_pos, 25)
    keys = pygame.key.get_pressed()

    if keys[pygame.K_UP]:
        player_pos.y -= 200 * dt
    if keys[pygame.K_DOWN]:
        player_pos.y += 200 * dt
    if keys[pygame.K_LEFT]:
        player_pos.x -= 200 * dt
    if keys[pygame.K_RIGHT]:
        player_pos.x += 200 * dt

    pygame.display.flip()

    dt = clock.tick(60) / 1000 #convertit le temps en secondes
        

pygame.quit()