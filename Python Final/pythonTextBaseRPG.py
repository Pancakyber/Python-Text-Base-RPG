#########################
#Game:                  #
#                       #
#Developed By Ryan Dydo #
#                       #
#Changelog: on github   # 
#                       #
#Version: Alpha 0.0.2   #
#########################
##Intilize Player Name and class
print("Before the games starts, what is your name?")
playerName = input("Enter Name: ")
 
##Import Random and Time
import time
import random
##Intialize Basic stuff
quitGame = True
newLocation = True
showMenu = True
##Initilize Player Stats
playerLevel = 1
playerMaxHealth = 100
playerHealth = 100
playerDamage = 10
gold = 5
karma = 50
xp = 0
talking = False
#Classes
classless = True
archerClass = False
wizardClass = False
knightClass = False
##Initialize Items
kingSword = False
kingStaff = False
kingBow = False
wizardStaff = False
nobleSword = False
archersBow = False
heavyArmor = False
lightArmor = False
mediumArmor = False
##Item Stats (these are constants)
KING_STAFF = 150
KING_SWORD = 100
KING_BOW = 50
WIZARD_STAFF = 15
NOBLE_SWORD = 10
ARCHERS_BOW = 5
LIGHT_ARMOR = 20
MEDIUM_ARMOR =30
HEAVY_ARMOR = 40
##Initialize Areas
location = "field"
#Initilize functions
def levelUp():
    global playerLevel, playerHealth, playerDamage
##    print(f"level: {level}")
    playerLevel = playerLevel + 1
    playerHealth = playerMaxHealth + 15
    playerDamage = playerDamage + 3
    print(f"you are now level {playerLevel}!")
def describeLocation():
    print()
    if location == "field":
        print("You wake up in a field otside of a city name Corak")
        print("The city lies to the north, but beware there are rumors that it is controlled by the dark lord.") 
        print("To the east lies the woods, it is full of peaceful creatures, it may hold a powerful item!")
        print("To the south is a cave where the goblin horde resides, they won't attack unless provoked!")
        print("To the west is a small farm, perhaps you could get info there.")
        print()
        print("North: city | East: woods | South: cave | West: farm")
        
    elif location == "town":
        print("You are in the streets of Corak.")
        print("If you head north you will be outside the castle")
        print("You walk into the city, to the east is a dark alleyway")
        print("To the west is a lively tavern")
        print("Going south goes back to the field")
        print()
        time.sleep(3)
        if darkKnightAlive:
            print("The dark knight approaches you in the street")
            print("Dark Knight: Hault right there! You are not allowed to be outside today!")
            time.sleep(1)
            print("Dark Knight: Today is the 5th year of the Dark Lord Mobius's rule of Corak!")
            time.sleep(1)
            print("Dark Knight: Get out of the street right now!")
            print()
        print("North: castle | East: alley | West: tavern | South: field")
    
    elif location == "cave":
        print("You are in the goblin cave.")
        if gobbyGoblinAlive:
            print("A small goblin approaches you!")
        print("North: field | South: Goblin Throne Room")
    elif location == "woods":
        print("You are in the peaceful woods.")
        print("East: shop | West: field | South: cabin")
    elif location == "farm":
        print("You are at a small farm.")
        print("There is an old man sitting in a rocking chair on the porch of the farm")
        print("Perhaps he has some information")
        print("East: field")
    elif location == "tavern":
        print("You are in a lively tavern.")
        print("East: town")
    elif location == "alley":
        print("You are in a dark alley.")
        print("West: town")
    elif location == "castle":
        print("You are outside the castle.")
        print("South: town")
    elif location == "shop":
        print("You find a shop and enter a shop in the middle of the woods")
        print("West: woods")
    elif location == "goblin":
        print("You head deeper in to the cave into the Goblin Throne Room")
        print("North: cave")
    elif location == "cabin":
        print("You find a cabin in the woods")
        print("North: woods")
    print()


##Returns the name of the place you end up in, or the same place if blocked.
##Every connection is written once, so adding a new area is just a new elif.
def getDestination(current, direction):
    if current == "field":
        if direction == "north":
            return "town"
        elif direction == "east":
            return "woods"
        elif direction == "south":
            return "cave"
        elif direction == "west":
            return "farm"

    elif current == "town":
        if direction == "north":
            if darkKnightAlive:
                print("The Dark Knight blocks your way!")
                return current
            return "castle"
        elif direction == "east":
            return "alley"
        elif direction == "west":
            return "tavern"
        elif direction == "south":
            return "field"

    elif current == "cave":
        if direction == "north":
            return "field"
        if direction == "south":
            return "goblin"

    elif current == "woods":
        if direction == "west":
            return "field"
        if direction == "east":
            return "shop"
        if direction == "south":
            return "cabin"
        
    elif current == "shop":
        if direction == "west":
            return "woods"

    elif current == "cabin":
        if direction == "north":
            return "woods"

    elif current == "goblin":
        if direction == "north":
            return "cave"
        
    elif current == "farm":
        if direction == "east":
            return "field"

    elif current == "tavern":
        if direction == "east":
            return "town"

    elif current == "alley":
        if direction == "west":
            return "town"

    elif current == "castle":
        if direction == "south":
            return "town"


    print("You can't go that way.")
    return current
##Initilize NPC
gobbyGoblinAlive = True
darkLordAlive = True
darkKnightAlive = True
farmerAlive = True
farmerNotMet = True
##Initilize NPC Health
gobbyGoblinHealth = 5
darkKnightHealth = 200
darkLordHealth = 500
farmerHealth = 50
##Party
gobbyInParty = False


if showMenu:
    print("----------------------------")
    print("WELCOME TO THE FALL OF CORAK")
    print("----------------------------")
    print("y = yes | n = no | q = quit ")
    print("h = help | i = inventory |  ")
    print("l = location | north = north")
    print("west = west | east = east   ")
    print("south = south | e = interact")
    print("f = fight |                 ")
    print("----------------------------")
    show_menu = False


###############################
##BELOW THIS LINE IS THE GAME##
###############################
while quitGame:
    while classless:
        print("""There are 3 classes to choose from
Archer
Wizard
Knight""")
        classSelection = str(input("Which class do you choose?: ")).lower()
        print()
        if classSelection == 'archer':
            archerClass = True
            archersBow = True
            heavyArmor = True
            playerDamage = playerDamage + ARCHERS_BOW
            playerMaxHealth = playerMaxHealth + HEAVY_ARMOR
            classless = False
            
        elif classSelection == 'wizard':
            wizardClass = True
            wizardStaff = True
            lightArmor = True
            playerDamage = playerDamage + WIZARD_STAFF
            playerMaxHealth = playerMaxHealth + LIGHT_ARMOR
            classless = False

        elif classSelection == 'knight':
            knightClass = True
            nobleSword = True
            mediumArmor = True
            playerDamage = playerDamage + NOBLE_SWORD
            playerMaxHealth = playerMaxHealth + MEDIUM_ARMOR
            classless = False
        else:
            print("not a real class")
            continue

        print(f"ah... so you are {playerName} the {classSelection}")
        print()
    if newLocation:
        describeLocation()
        newLocation = False

    action = input("what would you like to do?: ").lower()

    if action == "north" or action == "south" or action == "east" or action == "west":
        ##Old location will now be stored as location
        oldLocation = location
        #Location will then store a new location from the getDestination function
        location = getDestination(location, action)

        if location != oldLocation:
            newLocation = True

    elif action == "l":
        newLocation = True

    elif action == "q":
        quitGame = False


    ##Check if xp is greater than the playerLevel multiplied by 20 if it is reset xp and call the levelUp function
    if xp >= playerLevel * 20:
        xp = xp - playerLevel * 20
        levelUp()
        
        
    elif action == "h":
        showMenu = True
        
    elif action == "i":
        print("----Inventory----")
        print("-----------------")
        if wizardStaff:
            print("Wizard Staff")
        if nobleSword:
            print("Noble Sword")
        if archersBow:
            print("Archer Bow")
        if lightArmor:
            print("Light Armor")
        if mediumArmor:
            print("Medium Armor")
        if heavyArmor:
            print("Heavy Armor")
        if kingStaff:
            print("King's Staff")
        if kingBow:
            print("King's Bow")
        if kingSword:
            print("King's Sword")
            
    elif action == 'e':
        if location == "farm" and farmerAlive:
            if farmerNotMet == True:
                print("Farmer: Why hello adventurer, what is your name?")
                print("*You tell him your name*")
                print(f"{playerName}...What a nice name")
                print("Would you like to hear a story?")
                
                talking = True
                while talking == True:
                    action = input("y/n: ").lower()
                    if action == 'y':
                        print("Farmer: Not too long ago this Corak was ruled by King Shadura")
                        time.sleep(1)
                        print("Farmer: The king was a fair and honest king, a king who would put his people first")
                        time.sleep(1)
                        print("Farmer: Sadly... that may have been his biggest weakness...")
                        time.sleep(1)
                        print("Farmer: When the Dark Lord Mobius appeared, he took a large sum of the city's population hostage")
                        time.sleep(1)
                        print("Farmer: The king had no choice but to surrender the castle and crown")
                        time.sleep(1)
                        print("Farmer: Even after the king surrendered, Mobius executed him...")
                        time.sleep(1)
                        print("Farmer: Today marks the 5th year since that day, Mobius will have the whole city clear the streets")
                        time.sleep(1)
                        print("Farmer: Thank you, for listening to my story")
                        print("Farmer: I want you to have this")
                        if archerClass == True:
                            print("You have received the King's Bow")
                            kingBow = True
                            playerDamage = playerDamage + KING_BOW
                        elif knightClass == True:
                            print("You have received the King's Sword")
                            kingSword = True
                            playerDamage = playerDamage + KING_SWORD
                        elif wizardClass == True:
                            print("You have received the King's Staff")
                            kingStaff = True
                            playerDamage = playerDamage + KING_STAFF
                            karma = karma + 10
                        talking = False
                        farmerNotMet = False
                        break
                    elif action == 'n':
                        print("Farmer: Maybe another time...")
                        talking = False
                        break
                    else:
                        print("you can't do that")
                        continue
            
        if location == "cave" and gobbyGoblinAlive:
            print("Gobby: Hello I am gobby the goblin, do you have a gold coin I can borrow?")
            talking = True
            while talking == True:
                action = input("what would you to do?: ").lower()
                if action == 'y':
                    print("Gobby: Thank you so much! I'll help you in battle :)" )
                    gold = gold - 1
                    gobbyInParty = True
                    karma = karma + 5
                    xp = xp + 15
                    talking = False
                    break
                elif action == 'n':
                    print("Gobby: awwwwwww you have no coin for gobby :(")
                    talking = False
                    break
                else:
                    print("you can't do that")
                    continue
                    
        if location == "town" and darkKnightAlive:
            print("Dark Knight: Did you not hear me? GET OUT OF THE STREET!")

    elif action == 'f':
        if location == "farm" and farmerAlive:
            while farmerHealth > 0:
                farmer_attack = random.randint(10,13)
                
                combat = input("Would you like to attack or heal? a/h: ")
            
                if combat == 'a':
                    print("You attack the old farmer")
                    farmerHealth = farmerHealth - playerDamage
               
                elif combat == 'h':
                    print("you heal")
                    playerHealth = playerHealth + 10
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - farmer_attack
                print(f"your health: {playerHealth}")
                print(f"Farmer's health: {farmerHealth}")
                if farmerHealth <= 0:
                    farmerAlive = False
                    print("Farmer was defeated! +3 Gold")
                    print("You loot his house and find a legendary weapon")
                    if archerClass == True:
                        print("You found the King's Bow")
                        kingBow = True
                        playerDamage = playerDamage + KING_BOW
                    elif knightClass == True:
                        print("You found the King's Sword")
                        kingSword = True
                        playerDamage = playerDamage + KING_SWORD
                    elif wizardClass == True:
                        print("You found the King's Staff")
                        kingStaff = True
                        playerDamage = playerDamage + KING_STAFF
                    gold = gold + 3
                    karma = karma - 15
                    xp = xp + 20
                    playerHealth = playerMaxHealth
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break
                
        if location == "cave" and gobbyGoblinAlive:
            while gobbyGoblinHealth > 0:
                goblin_attack = random.randint(1,3)
                
                combat = input("Would you like to attack or heal? a/h: ")
            ##each attack option hits the goblin
                if combat == 'a':
                    print("You attack poor Gobby")
                    gobbyGoblinHealth = gobbyGoblinHealth - playerDamage
            ##Heal option during combat    
                elif combat == 'h':
                    print("you heal")
                    playerHealth = playerHealth + 10
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - goblin_attack
                print(f"your health: {playerHealth}")
                print(f"Gobby's health: {gobbyGoblinHealth}")
                if gobbyGoblinHealth <= 0:
                    gobbyGoblinAlive = False
                    print("Gobby was defeated! +3 Gold")
                    gold = gold + 3
                    karma = karma - 10
                    xp = xp + 20
                    playerHealth = playerMaxHealth
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break
            
        if location == "town" and darkKnightAlive:
            while darkKnightHealth > 0:
                darkKnight_attack = random.randint(20,25)
                
                combat = input("Would you like to attack or heal? a/h: ")
                if combat == 'a':
                    print("You attack the Dark Knight")
                    darkKnightHealth = darkKnightHealth - playerDamage  
                elif combat == 'h':
                    print("you heal")
                    playerHealth = playerHealth + 10
                else:
                    print("you can't do that")
                    continue
               
                playerHealth = playerHealth - darkKnight_attack
                print(f"your health: {playerHealth}")
                print(f"Dark Knight's health: {darkKnightHealth}")
                if darkKnightHealth <= 0:
                    darkKnightAlive = False
                    print("Dark Knight was defeated! +3 Gold")
                    gold = gold + 3
                    karma = karma + 10
                    xp = xp + 60
                    playerHealth = playerMaxHealth
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break
            
    
