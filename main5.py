import math
import random
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT =  500
PLAYER_START_X = 370
PLAYER_START_Y = 380
Food_START_Y_MIN = 50
Food_START_Y_MAX = 150
Food_SPEED_X = 4
Food_SPEED_Y = 40
COLLISION_DISTANCE = 27

pygame.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
background = pygame.image.load('candyland.png')

pygame.display.set_caption("Blueberry Eat")
icon = pygame.image.load('open-mouth-character.png')

playerImg = pygame.image.load('open-mouth-character.png')
playerX = PLAYER_START_X
playerY = PLAYER_START_Y
playerX_change = 0

FOODimg = ['blueberry food.png']
FOODX = []
FOODY = []
FOODyX_change = []
FOODY_change = []
num_of_foods = 4

for i in range(num_of_foods):
    FOODimg.append(pygame.image.load(''))
    FOODX.append(random.randint(0, SCREEN_WIDTH - 64))
    FOODY.append(random.randint(FOOD_START_Y_MIN, FOOD_START_Y_MAX))

    FOODX_change.append(FOOD_SPEED_X)
    FOODY_change.append(FOOD_SPEED_Y)


score_value = 0
font = pygame.font.Font('Ariel' , 32)
textX = 10
textY = 10

