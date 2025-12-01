import pygame
from ant import Ant, Pheramone
from food import Food
import random
from nest import Nest
import copy
from matplotlib import pyplot as plt

# pygame setup
pygame.init()
monitors = pygame.display.get_desktop_sizes()[0]
WIN_HEIGHT = monitors[1]-50
WIN_WIDTH = monitors[0]
screen = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
clock = pygame.time.Clock()
running = True
dt = 0
opInfo = {}
getOpInfo = False

def clock_function(func):
    if getOpInfo:
        funcHistory = []
        frames = createInfiGen(0)
        opInfo[func.__name__] = [funcHistory,frames]
    def wrapper(*args,**kwargs):
        if getOpInfo:
            clock.tick()
        me = func(*args,**kwargs)
        if getOpInfo:
            next(frames)
            funcHistory.append(clock.tick())
        return me
    return wrapper

def createInfiGen(start):
    more = 0
    while True:
        more += 1
        yield start + more

@clock_function
def updt_things(things, dt):
    #move_ants
    if dt % 3 == 0:
        for ant in things['Ants']:
            things['Phera'].append(ant.create_pheramone())
    for ant in things['Ants']:
        ant.move()
    for phera in things['Phera']:
        phera.fade()
        if phera.strength < 0:
            things['Phera'].remove(phera)

@clock_function
def draw_things(things, scr):
    for key in things:
        for i in things[key]:
            pygame.draw.ellipse(scr, i.color, i.rect)
            if isinstance(i, Nest):
                i.update_food_count(scr)


@clock_function
def check_collisions(things):
    thingDictCopy = copy.copy(things)
    del thingDictCopy['Ants']
    foodLis = thingDictCopy['Food'][:]
    for i in thingDictCopy['Food']:
        if i.ant is not None:
            foodLis.remove(i)
    thingDictCopy['Food'] = foodLis
    thingListListSmelly = thingDictCopy.values()
    thingsListSmelly = [thing for thingList in thingListListSmelly for thing in thingList]
    del thingDictCopy['Phera']
    thingListList = thingDictCopy.values()
    thingsList = [thing for thingList in thingListList for thing in thingList]

    for ant in things['Ants']:
        #First handle ant collisions
        col = ant.rect.collidelist(thingsList)
        if col != -1:
            colObj = thingsList[col]
            if isinstance(colObj, Food) and str(ant.food) != 'Food':
                ant.food = colObj
                colObj.ant = ant
                ant.direction = ant.direction * -1
                assert str(ant.food) == 'Food'
                assert isinstance(colObj.ant, Ant)
                #print(f"DEBUG: antfood {ant.food}")
            elif isinstance(colObj, Nest):
                #print(f"DEBUG: randant.food {ant.food}")
                if str(ant.food) == 'Food':
                    colObj.foodCount += 1
                    try:
                        things['Food'].remove(ant.food)
                        ant.food.delete()
                        ant.food = None
                        ant.direction = ant.direction * -1
                    except ValueError:
                        print(f"DEBUG: reset ant")
                        ant.food = None
                        ant.direction = ant.direction * -1

        #Handle ant sight
        col2 = ant.sightBox.collidelistall(thingsListSmelly)
        for i in col2:
            col2Obj = thingsListSmelly[i]
            ant.inSightList.append(col2Obj)


def food_dump(size, things):
    xChoice = list(range(100,(WIN_WIDTH // 2) - 150)) + list(range((WIN_WIDTH // 2) + 150, WIN_WIDTH - 100))
    yChoice = list(range(100,(WIN_HEIGHT // 2) - 150)) + list(range((WIN_HEIGHT // 2) + 150, WIN_HEIGHT - 100))
    x = random.choice(xChoice)
    y = random.choice(yChoice)
    for i in range(size+1):
        things['Food'].append(Food(x + random.randrange(100) - 50, y + random.randrange(100) - 50))








if __name__ == "__main__":


    thingsDic = {}
    thingsDic['Phera'] = []
    thingsDic['Ants'] = []
    thingsDic['Food'] = []
    thingsDic['Nest'] = [Nest(WIN_WIDTH//2, WIN_HEIGHT//2)]
    for i in range(30):
        thingsDic['Ants'].append(Ant((WIN_WIDTH//2, WIN_HEIGHT//2), (WIN_WIDTH, WIN_HEIGHT)))

    for i in range(6):
        food_dump(random.randrange(20,50) ,thingsDic)

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                if getOpInfo:
                    colors = ('b','g','r')
                    count = 0
                    for key in opInfo:
                        plt.plot(range(next(opInfo[key][1])-1),opInfo[key][0],colors[count],label=key)
                        count += 1
                    plt.savefig(f"opInfo.png")
                    plt.clf()

        # fill the screen with a color to wipe away anything from last frame
        screen.fill(pygame.Color(255, 255, 255))

        # RENDER YOUR GAME HERE--------------------------------------------------------------------------------------------------------
        updt_things(thingsDic, dt)
        check_collisions(thingsDic)
        draw_things(thingsDic, screen)

        #------------------------------------------------------------------------------------------------------------------------------

        # flip() the display to put your work on screen
        pygame.display.flip()
        dt = dt % 100
        clock.tick(60)  # limits FPS to 60
        dt += 1

    pygame.quit()