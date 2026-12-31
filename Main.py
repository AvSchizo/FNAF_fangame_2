import pygame
pygame.init()

from decimal import Decimal as decimal







def awesomeTime():
	base = str(game["time"])
	using = decimal(base[:-1])
	# gets minute number
	gonna = str(decimal(int(using/60)))
	gonna += ":"
	seconds = using%60
	if seconds < 10:
		gonna += "0"
	gonna += str(seconds)

	return gonna





class doorClass():

	def __init__(self, LorR):
		# 0: open, 1: closing, 2: closed, 3: opening
		self.state = 0
		self.prog = 0
		self.side = LorR
		self.sprites = [
			pygame.image.load(f"door{LorR}_0").convert_alpha(),
			pygame.image.load(f"door{LorR}_1_1").convert_alpha(),
			pygame.image.load(f"door{LorR}_1_2").convert_alpha(),
			pygame.image.load(f"door{LorR}_1_3").convert_alpha(),
			pygame.image.load(f"door{LorR}_2").convert_alpha(),
			pygame.image.load(f"door{LorR}_3_1").convert_alpha(),
			pygame.image.load(f"door{LorR}_3_2").convert_alpha(),
			pygame.image.load(f"door{LorR}_3_3").convert_alpha(),
		]
	


	def update(self):

		if self.state == 1:
			if self.prog >= 3 :
				self.state = 2
				self.prog = 0
			else:
				self.prog += 1

		if self.state == 3:
			if self.prog >= 3 :
				self.state = 0
				self.prog = 0
			else:
				self.prog += 1



	def draw(self):
		if self.side:











fonts = {
	"mainTimer": pygame.font.Font("assets/fonts/IBMPlexMono-Regular.ttf", 40),
}






screen = pygame.Surface([1920, 1080])
window = pygame.display.set_mode([528, 297])
clock = pygame.time.Clock()





endTime = 270
rotateSpeed = 40




mainBG_surf = pygame.image.load("assets/backgrounds/Main_Background.png").convert_alpha()
mainBG_rect = mainBG_surf.get_rect(midtop = [screen.get_width()/2, 0])




fadeObj = pygame.Surface(screen.get_size(), pygame.SRCALPHA)






game = {}
def startNight():
	game["state"] = 1
	game["time"] = decimal("0.00")
	game["power"] = 10000
	game["fadeAlpha"] = 0
	game["position"] = 0
	game["rotDir"] = 0
	game["rotProg"] = 0
	game["camsUp"] = False
	game["doorleft"] = doorClass(0)
	game["doorright"] = doorClass(1)







startNight()
currentFrame = 0
while True:

	currentFrame += 1


	for event in pygame.event.get():

		if event.type == pygame.QUIT:
			quit()
		

		if game["state"] == 1:

			if game["camsUp"]:
				pass
			

			if not game["camsUp"]:

				if event.type == pygame.KEYDOWN:

					if event.key == pygame.K_a and game["rotProg"] == 0 and game["position"] > -1:
						game["position"] -= 1
						game["rotDir"] = -1
						game["rotProg"] = 36
					if event.key == pygame.K_d and game["rotProg"] == 0 and game["position"] < 1:
						game["position"] += 1
						game["rotDir"] = 1
						game["rotProg"] = 36
					
					if event.key == pygame.K_q:
						if game["doorleft"].state == 0:
							game["doorleft"].state = 1
							game["doorleft"].prog = 0
						elif game["doorleft"].state == 2:
							game["doorleft"].state = 3
							game["doorleft"].prog = 0

					if event.key == pygame.K_e:
						if game["doorright"].state == 0:
							game["doorright"].state = 1
							game["doorright"].prog = 0
						elif game["doorright"].state == 2:
							game["doorright"].state = 3
							game["doorright"].prog = 0
	





	# main loop
	if game["state"] == 1:

		game["time"] += decimal("0.01")

		if game["time"] >= endTime:
			game["state"] = 2
			game["fadeAlpha"] = 0
			continue
		
		if game["rotProg"] > 0:
			game["rotProg"] -= 1
			mainBG_rect.left -= rotateSpeed*game["rotDir"]

		if mainBG_rect.right < screen.get_width():
			mainBG_rect.right = screen.get_width()
			game["rotProg"] = 0
			game["position"] = 1
		if mainBG_rect.left > 0:
			mainBG_rect.left = 0
			game["rotProg"] = 0
			game["position"] = -1

		if game["rotProg"] == 0:
			game["rotDir"] = 0
	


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


	# main loop and fadeout
	if game["state"] in [1, 2]:

		screen.blit(mainBG_surf, mainBG_rect)


		mainTimer = fonts["mainTimer"].render(awesomeTime(), True, "white")
		screen.blit(mainTimer, mainTimer.get_rect(topright=[screen.get_width()-10, 0]))
	

		if game["state"] == 2:
			fadeObj.fill([0, 0, 0, game["fadeAlpha"]])
			screen.blit(fadeObj, [0, 0])







	window.blit(pygame.transform.scale(screen, window.get_size()), [0]*2)

	pygame.display.update()
	clock.tick(100)