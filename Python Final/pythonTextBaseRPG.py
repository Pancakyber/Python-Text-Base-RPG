#########################
#Game:                  #
#                       #
#Developed By Ryan Dydo #
#                       #
#Changelog: on github   # 
#                       #
#Version: Beta 0.1.0    #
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
##Initilize Player Stats
playerLevel = 1
playerMaxHealth = 100
playerHealth = 100
playerDamage = 10
gold = 5
karma = 50
xp = 0
talking = False
heal = 25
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
arcaneArmor = False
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
ARCANE_ARMOR = 100
##Initialize Areas
location = "field"
#Initilize functions
##Cool type writer effect
def typeText(text, delay=0.03):
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(delay)
    print()
def decideEnding():
    if playerHealth > 0:
        if karma >= 100:
            ending = "Good Ending"
            print("Corak is back to being a peaceful land")
            print("You assume the position of King with a majority of people vouching for you")
            print("You will forever be known as the one who free Corak from the shackles of Mobius, The Dark Lord!")
            print(ending)
        if karma >= 41 and karma <= 99:
            ending = "Neutral Ending"
            print("You have defeated The Dark Lord")
            print("The throne lies empty, but you do not take it")
            print("Everyone in the kingdom does not know what to make of you")
            print(ending)
        if karma <= 40:
            ending = "Bad ending"
            print("Lying before you is an empty throne")
            print("You walk up to it and sit in it")
            print("This is your kingdom now")
            typeText("NO ONE CAN STOP YOU")
            print(ending)
    else:
        ending = "You Died"
        print(ending)
    ending_file = open('ending.txt', 'a')     
    ending_file.write(str(ending) + '\n')      
							  
    ending_file.close() 
        
def levelUp():
    global playerLevel, playerMaxHealth, playerDamage
##    print(f"level: {level}")
    playerLevel = playerLevel + 1
    playerMaxHealth = playerMaxHealth + 15
    playerDamage = playerDamage + 3
    print(f"you are now level {playerLevel}!")
def describeLocation():
    print()
    if location == "field":
        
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
        print("If you keep going south, you will reach the goblin throne room")
        print("The goblin king is cruel but will be fair if you are willing to make a deal")
        
        if gobbyGoblinAlive:
            print("A small goblin approaches you!")
            print("It looks like he wants something...")
        print("North: field | South: Goblin Throne Room")
        
    elif location == "woods":
        print("You are in the peaceful woods.")
        print("There has been rumors of a powerful piece of armor that will be granted to anyone strong enough to beat the guardian")
        print("Looking south you see smoke rising above the trees")
        if not arcaneArmor:
            print("There appears to be a suit of armor embedded into a pile of rocks nearby")
        print("West: field | South: cabin")
        
    elif location == "farm":
        print("You are at a small farm.")
        print("There is an old man sitting in a rocking chair on the porch of the farm")
        print("Perhaps he has some information")
        print("East: field")
        
    elif location == "tavern":
        print("You enter the small tavern")
        print("The tavern is full of people all drinking")
        print("The mood is dismal, which is the opposite of what you expected")
        if bjornAlive:
            print("A tall hulking man comes up to you")
        
        print("East: town")
        
    elif location == "alley":
        print("You are in a dark alley.")
        if shakirAlive:
            print("*A dark figure approaches you*")
            print("Dark Figure: Give me your money")

        print("West: town")
        
    elif location == "castle":
        print("You are outside the castle.")
        if zakirAlive:
            print("Zakir: You cannot stop the Dark Lord!")
        print("South: town | North: Dark Lord (No going back beyond this point)")
        
    elif location == "shop":
        print("You find a shop and enter a shop in the middle of the woods")
        print("West: woods")
        
    elif location == "goblin":
        print("You head deeper in to the cave into the Goblin Throne Room")
        print("There is a pile of gold that almost reaches the ceiling")
        
        print("North: cave")
        
    elif location == "cabin":
        print("You find a cabin in the woods")
        print("There is a man chopping wood beside the cabin")
            
        print("North: woods")

    elif location == "darklord":
        print(f"Dark Lord: Ahhhh.... {playerName} I've been expecting you")
        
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
        if direction == "south":
            return "cabin"
        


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
        if direction == "north":
            if zakirAlive:
                print("Zakir blocks your way!")
                return current
            return "darklord"


    print("You can't go that way.")
    return current
##Initilize NPC
batoAlive = True
bjornAlive = True
craneAlive = True
gobbyGoblinAlive = True
goblinKingAlive = True
darkLordAlive = True
darkKnightAlive = True
farmerAlive = True
farmerNotMet = True
shakirAlive = True
shopKeepAlive = True
zakirAlive = True

##Initilize NPC Health
batoHealth = 150
bjornHealth = 120
craneHealth = 200
gobbyGoblinHealth = 5
goblinKingHealth = 250
darkKnightHealth = 200
darkLordHealth = 600
farmerHealth = 50
shakirHealth = 100
zakirHealth = 100
shopKeepHealth = 50
##Party
gobbyInParty = False
shakirInParty = False
craneInParty = False


def showMenu():
    print("----------------------------")
    print("WELCOME TO THE FALL OF CORAK")
    print("----------------------------")
    print("y = yes | n = no | q = quit ")
    print("h = help | i = inventory |  ")
    print("l = location | north = north")
    print("west = west | east = east   ")
    print("south = south | e = interact")
    print("f = fight | stats = stats   ")
    print("----------------------------")
    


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
        print("You wake up in a field otside of a city name Corak")
    while xp >= playerLevel * 20:
        xp = xp - playerLevel * 20
        levelUp()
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

    elif action == "stats":
        print(f"Health: {playerHealth}")
        print(f"Damage: {playerDamage}")
        
    elif action == "h":
        showMenu()
        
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
        if arcaneArmor:
            print("Arcane Armor")
            
    elif action == 'e':
        if location == "tavern" and bjornAlive:
            print("Bjorn: Why hello stranger, welcome to Corak!")
            print("*He smiles at you*")
            print("Bjorn: Care for a drink?")
            talking = True
            while talking == True:
                action = input("y/n: ").lower()
                if action == 'y':
                    print("Bjorn: Yeaaaaaaah")
                    print("*He raises a pint*")
                    time.sleep(1)
                    typeText("*Some time passes*")
                    print("So can I join your adventure?")
                    action = input("y/n: ").lower()
                    if action == 'y':
                        typeText("OHHHHHH YEAHHHHHHH!")
                        bjornInParty = True
                        playerDamage = playerDamage + 20
                        bjornAlive = False
                        break
                    if action == 'n':
                        print("Oh well, if you need me I'll be here")
                        break
                    else:
                        print("you can't do that")
                if action == 'n':
                    print("Bjorn: well ain't you a party pooper")
                    typeText("*not like anybody was celebrating anyways*")
                    break
                else:
                    print("you can't do that")
        if location == "woods" and batoAlive:
            print("Bato, The Elder Guardian awakes from his slumber")
            while batoHealth > 0:
                bato_attack = random.randint(25,28)

                combat = input("Would you like to attack or heal? a/h: ").lower()
                if combat == 'a':
                    print("You attack Bato")
                    batoHealth = batoHealth - playerDamage
                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - bato_attack
                print(f"your health: {playerHealth}")
                print(f"Bato's health: {batoHealth}")
                if batoHealth <= 0:
                    print("Bato was defeated!")
                    print("You have received Arcane Armor")
                    batoAlive = False
                    arcaneArmor = True
                    playerMaxHealth = playerMaxHealth + ARCANE_ARMOR
                    xp = xp + 60
                    playerHealth = playerMaxHealth
                    break
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break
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
                            karma = karma + 10
                        elif knightClass == True:
                            print("You have received the King's Sword")
                            kingSword = True
                            playerDamage = playerDamage + KING_SWORD
                            karma = karma + 10
                        elif wizardClass == True:
                            print("You have received the King's Staff")
                            kingStaff = True
                            playerDamage = playerDamage + KING_STAFF
                            karma = karma + 10
                        talking = False
                        farmerAlive = False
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
                    if gold >= 5:
                        print("Gobby: Thank you so much! I'll help you in battle :)" )
                        gold = gold - 1
                        gobbyInParty = True
                        playerDamage = playerDamage + 2
                        karma = karma + 5
                        xp = xp + 15
                        talking = False
                        gobbyGoblinAlive = False
                        break
                    else:
                        print("You don't have enough gold")
                elif action == 'n':
                    print("Gobby: awwwwwww you have no coin for gobby :(")
                    talking = False
                    gobbyGoblinAlive = False
                    break
                else:
                    print("you can't do that")
                    continue
                    
        if location == "town" and darkKnightAlive:
            print("Dark Knight: Did you not hear me? GET OUT OF THE STREET!")

        if location == "alley" and shakirAlive:
            if gold >= 50:
                print("*You hand over 50 gold")
                print("Dark Figure: That was easy!")
                karma = karma + 10
                gold = gold -50
            else:
                print("Dark Figure: Tis a pity you don't have what I need")
                print("Dark Figure: Your head will do")
                while shakirHealth > 0:
                    shakir_attack = random.randint(12,16)

                    combat = input("Would you like to attack or heal? a/h: ").lower()
                    if combat == 'a':
                        print("You attack the Dark Figure")
                        shakirHealth = shakirHealth - playerDamage
                    elif combat == 'h':
                        print("you heal")
                        playerHealth = min(playerHealth + heal, playerMaxHealth)
                    else:
                        print("you can't do that")
                        continue
                    playerHealth = playerHealth - shakir_attack
                    print(f"your health: {playerHealth}")
                    print(f"Dark Figure's health: {shakirHealth}")
                    if shakirHealth <= 0:
                        print("The Dark Figure falls to her knees")
                        print("Dark Figure: Wait... please, have mercy!")
                        print("*The Dark Figure removes her hood*")
                        print("Shakir: My name is Shakir, I just need the money to get my brother's soul back")
                    if playerHealth <= 0:
                        print("You Die!")
                        quitGame = False
                        break
                        while True:
                            choice = input("Would you like to spare or kill her? s/k: ").lower()
                            if choice == 's':
                                print("Shakir: Thank you... can I join you on your adventure, I want to save my brother")
                                choice = input("Will she join your party? y/n: ").lower()
                                if choice == 'y':
                                    print("Shakir: Thank you.. you won't regret this!")
                                    shakirInParty = True
                                    karma = karma + 20
                                    playerDamage = playerDamage + 12
                                    break
                                if choice == 'n':
                                    print("Shakir: I see.. I will not get in your way")
                                    karma = karma + 10
                                    break
                            elif choice == 'k':
                                print("You finish off the Dark Figure and take her gold. +25 Gold")
                                gold = gold + 25
                                karma = karma - 10
                                break
                            else:
                                print("you can't do that")
                        

                        shakirAlive = False
                        xp = xp + 30
                        playerHealth = playerMaxHealth
                        break
                

    elif action == 'f':
        if location == "tavern" and bjornAlive:
            print("I knew you would be a party pooper")
            print("*He lunges at you*")
            while bjornHealth > 0:
                bjorn_attack = random.randint(14,18)

                combat = input("Would you like to attack or heal? a/h: ").lower()
                if combat == 'a':
                    print("You attack Bjorn")
                    bjornHealth = bjornHealth - playerDamage
                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - bjorn_attack
                print(f"your health: {playerHealth}")
                print(f"Bjorn's health: {bjornHealth}")
                if bjornHealth <= 0:
                    print("Bjorn was defeated!")

                    while True:
                        choice = input("Would you like to spare or kill him? s/k: ").lower()
                        if choice == 's':
                            print("You spare Bjorn")
                            print("Maybe you aren't a party pooper, but you best get outta of here")
                            karma = karma + 10
                            break
                        elif choice == 'k':
                            print("You finish off Bjorn and take his gold. +20 Gold")
                            gold = gold + 20
                            karma = karma - 10
                            break
                        else:
                            print("you can't do that")

                    bjornAlive = False
                    xp = xp + 30
                    playerHealth = playerMaxHealth
                    break
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break

        if location == "goblin" and goblinKingAlive:
            while goblinKingHealth > 0:
                goblinKing_attack = random.randint(20,23)

                combat = input("Would you like to attack or heal? a/h: ").lower()
                if combat == 'a':
                    print("You attack The Goblin King")
                    goblinKingHealth = goblinKingHealth - playerDamage
                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - goblinKing_attack
                print(f"your health: {playerHealth}")
                print(f"The Goblin King's health: {goblinKingHealth}")
                if goblinKingHealth <= 0:
                    print("The Goblin King falls to the floor")
                    print("The Goblin King: Not fair! Not fair!")
                    print("The Goblin King: Please don't kill me!")

                    while True:
                        choice = input("Would you like to spare or kill him? s/k: ").lower()
                        if choice == 's':
                            print("The Goblin King: So you don't have the guts to finish me off?")
                            print("Crane: I see... leaving a defeated warrior with his head down")
                            karma = karma + 10
                            break
                        elif choice == 'k':
                            print("The Goblin King: WAIT WAIT WAIT")
                            print("You take the head of The Goblin King +250 Gold")
                            gold = gold + 250
                            karma = karma - 10
                            break
                        else:
                            print("you can't do that")


                    goblinKingAlive = False
                    xp = xp + 30
                    playerHealth = playerMaxHealth
                    break
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break
        if location == "cabin" and craneAlive:
            while craneHealth > 0:
                crane_attack = random.randint(22,30)

                combat = input("Would you like to attack or heal? a/h: ").lower()
                if combat == 'a':
                    print("You attack Crane")
                    craneHealth = craneHealth - playerDamage
                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - crane_attack
                print(f"your health: {playerHealth}")
                print(f"Crane's health: {craneHealth}")

                if craneHealth <= 0:
                    print("Crane drops his axe and raises his hands")
                    print("Crane: I surrender strong warrior")
                    print("Crane: If you spare me, I will join you party")

                    while True:
                        choice = input("Would you like to spare or kill him? s/k: ").lower()
                        if choice == 's':
                            print("Crane: Does this mean I am in your party warrior?")

                            choice = input("Will he join your party? y/n: ").lower()
                            if choice == 'y':
                                print("Crane: Very well!")
                                craneInParty = True
                                karma = karma + 20
                                playerDamage = playerDamage + 22
                                break
                            if choice == 'n':
                                print("Crane: I see... leaving a defeated warrior with his head down")
                                karma = karma + 10
                                break
                        elif choice == 'k':
                            print("Crane: falling in battle.. tis a good way to go")
                            print("You finish off Crane and take his gold. +25 Gold")
                            gold = gold + 25
                            karma = karma - 10
                            break
                        else:
                            print("you can't do that")
                    craneAlive = False
                    xp = xp + 30
                    playerHealth = playerMaxHealth
                    break
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break
        if location == "alley" and shakirAlive:
            while shakirHealth > 0:
                shakir_attack = random.randint(12,16)

                combat = input("Would you like to attack or heal? a/h: ").lower()
                if combat == 'a':
                    print("You attack the Dark Figure")
                    shakirHealth = shakirHealth - playerDamage
                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - shakir_attack
                print(f"your health: {playerHealth}")
                print(f"Dark Figure's health: {shakirHealth}")

                if shakirHealth <= 0:
                    print("The Dark Figure falls to her knees")
                    print("Dark Figure: Wait... please, have mercy!")
                    print("*The Dark Figure removes her hood*")
                    print("Shakir: My name is Shakir, I just need the money to get my brother's soul back")

                    while True:
                        choice = input("Would you like to spare or kill her? s/k: ").lower()
                        if choice == 's':
                            print("Shakir: Thank you... can I join you on your adventure, I want to save my brother")
                            choice = input("Will she join your party? y/n: ").lower()
                            if choice == 'y':
                                print("Shakir: Thank you.. you won't regret this!")
                                shakirInParty = True
                                karma = karma + 20
                                playerDamage = playerDamage + 12
                                break
                            if choice == 'n':
                                print("Shakir: I see.. I will not get in your way")
                                karma = karma + 10
                                break
                        elif choice == 'k':
                            print("You finish off the Dark Figure and take her gold. +25 Gold")
                            gold = gold + 25
                            karma = karma - 10
                            break
                        else:
                            print("you can't do that")


                    shakirAlive = False
                    xp = xp + 30
                    playerHealth = playerMaxHealth
                    break
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break

        if location == "farm" and farmerAlive:
            print("Farmer: But why.....")
            while farmerHealth > 0:
                farmer_attack = random.randint(10,13)

                combat = input("Would you like to attack or heal? a/h: ")

                if combat == 'a':
                    print("You attack the old farmer")
                    farmerHealth = farmerHealth - playerDamage

                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - farmer_attack
                print(f"your health: {playerHealth}")
                print(f"Farmer's health: {farmerHealth}")
                if farmerHealth <= 0:
                    farmerAlive = False
                    print("Farmer was defeated! +20 Gold")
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
                    gold = gold + 20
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
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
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
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue

                playerHealth = playerHealth - darkKnight_attack
                print(f"your health: {playerHealth}")
                print(f"Dark Knight's health: {darkKnightHealth}")
                if darkKnightHealth <= 0:
                    darkKnightAlive = False
                    print("Dark Knight was defeated! +30 Gold")
                    gold = gold + 30
                    karma = karma + 10
                    xp = xp + 60
                    playerHealth = playerMaxHealth
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break

        if location == "woods" and batoAlive:
            print("Bato, The Elder Guardian awakes from his slumber")
            while batoHealth > 0:
                bato_attack = random.randint(25,28)

                combat = input("Would you like to attack or heal? a/h: ").lower()
                if combat == 'a':
                    print("You attack Bato")
                    batoHealth = batoHealth - playerDamage
                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - bato_attack
                print(f"your health: {playerHealth}")
                print(f"Bato's health: {batoHealth}")
                if batoHealth <= 0:
                    print("Bato was defeated!")
                    print("You have received Arcane Armor")
                    batoAlive = False
                    arcaneArmor = True
                    playerMaxHealth = playerMaxHealth + ARCANE_ARMOR
                    xp = xp + 60
                    playerHealth = playerMaxHealth
                    break
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break

        if location == "castle" and zakirAlive:
            while zakirHealth > 0:
                zakir_attack = random.randint(18,22)

                combat = input("Would you like to attack or heal? a/h: ").lower()
                if combat == 'a':
                    print("You attack Zakir")
                    zakirHealth = zakirHealth - playerDamage
                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - zakir_attack
                print(f"your health: {playerHealth}")
                print(f"Zakir's health: {zakirHealth}")
                if zakirHealth <= 0:
                    print("Zakir was defeated!")

                    while True:
                        choice = input("Would you like to spare or kill him? s/k: ").lower()
                        if choice == 's':
                            print("You spare Zakir")
                            karma = karma + 10
                            if shakirInParty:
                                print("Shakir: Don't hurt him anymore, I think his soul came back!")
                            break
                        elif choice == 'k':
                            print("You finish off Zakir and take his gold. +40 Gold")
                            gold = gold + 40
                            karma = karma - 10
                            if shakirInParty:
                                print("Shakir: Why would you do that! He was already defeated!")
                                print("Shakir: I'm leaving your party, don't talk to me again")
                                shakirInParty = False
                                playerDamage = playerDamage - 12
                            break
                        else:
                            print("you can't do that")

                    zakirAlive = False
                    xp = xp + 50
                    playerHealth = playerMaxHealth
                    break
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    break
                
        if location == "darklord" and darkLordAlive:
            while darkLordHealth > 0:
                darklord_attack = random.randint(25,32)

                combat = input("Would you like to attack or heal? a/h: ").lower()
                if combat == 'a':
                    print("You attack The Dark Lord")
                    darkLordHealth = darkLordHealth - playerDamage
                elif combat == 'h':
                    print("you heal")
                    playerHealth = min(playerHealth + heal, playerMaxHealth)
                else:
                    print("you can't do that")
                    continue
                playerHealth = playerHealth - darklord_attack
                print(f"your health: {playerHealth}")
                print(f"The Dark Lord's health: {darkLordHealth}")
                if darkLordHealth <= 0:
                    print("The Dark Lord was defeated!")
                    darkLordAlive = False
                    xp = xp + 50
                    playerHealth = playerMaxHealth
                    decideEnding()
                    quitGame = False
                    break
                if playerHealth <= 0:
                    print("You Die!")
                    quitGame = False
                    decideEnding()
                    break
            
    if playerHealth <= 0:
        print("Hint: Try going to the farmer or the woods")
