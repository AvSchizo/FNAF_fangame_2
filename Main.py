import pygame
pygame.init()

from decimal import Decimal as decimal





screen = pygame.Surface([1600, 900])
window = pygame.display.set_mode([528, 297])
clock = pygame.time.Clock()





endTime = 270





fadeObj = pygame.Surface(screen.get_size())






game = {}
def startNight():
	game["state"] = 1
	game["time"] = decimal("0")
	game["fadeAlpha"] = 0







startNight()
currentFrame = 0
while True:

	currentFrame += 1


	for event in pygame.event.get():

		if event.type == pygame.QUIT:
			quit()
	





	# main loop
	if game["state"] == 1:

		game["time"] += decimal("0.01")
		if game["time"] >= endTime:
			game["state"] = 2
			game["fadeAlpha"] = 0
	


	# winning fade
	elif game["state"] == 2:
		if game["fadeAlpha"] >= (254):
			game["state"] = 3
			game["fadeAlpha"] = 0
			print("u win")
		else:
			game["fadeAlpha"] += 1
	


	# win screen
	elif game["state"] == 3:
		startNight()












	screen.fill("magenta")







	window.blit(pygame.transform.scale(screen, window.get_size()), [0]*2)

	pygame.display.update()
	clock.tick(100)
