import pygame
pygame.init()





screen = pygame.Surface([1600, 900])
window = pygame.display.set_mode([528, 297])
clock = pygame.time.Clock()





currentFrame = 0
while True:

	currentFrame += 1


	for event in pygame.event.get():

		if event.type == pygame.QUIT:
			quit()
	




	screen.fill("lavender")





	window.blit(pygame.transform.scale(screen, window.get_size()), [0]*2)

	pygame.display.update()
	clock.tick(100)
