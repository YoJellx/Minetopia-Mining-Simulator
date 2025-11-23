import time, random, turtle

Player_is_alive = True
health = 100
already_rich = False
Leather_Armor = 0
Iron_Armor = 0
Forged_Armor = 0


def calculate_total_resources( iron_ores, gold_ores, diamond_ores):
    total_ores = iron_ores + gold_ores + diamond_ores
    return total_ores

def need_more_resources(total_resources):
    if total_resources <= 0:
        return True
    else:
        return False
        
def get_event():
    num = random.randint(1,60)
    global health
    if num >= 1 and num <= 20:
        print("You found some ores!")
        return "ores"
    if num >= 21 and num <= 25:
        print("You found some buried treasure...")
        return "treasure"
    if num >= 26 and num <= 35:
        print("A piece of dripstone fell on you..")
        print("You lost 25 health!")
        health = health - 25
        print("You now have", health, "health.")

    if num == 37:
        print("You stumble into a vast cave. Diamonds line the cave walls, glowing with color.")
        time.sleep(2)
        print("You have found the motherload...")
        time.sleep(2)
        print("You gained 100 diamonds!")
        return "motherload"
    
    if num >= 38 and num <= 40:
        print("You found glowing mushrooms.")
        num = random.randint(1,2)
        if num == 1:
            print("They release poisonous gas, and you lose 25 health.")
            health = health - 25
            time.sleep(2)
            print("You now have",health,"health.")
        if num == 2:
            print("They emit a powerful aura, and you gain 25 health!")
            health = health + 25
            time.sleep(2)
            print("You now have",health,"health.")
    if num >= 41 and num <= 45:
        print("You accidentally fall into a tar pit.")
        time.sleep(2)
        print("You lost 50 health")
        health = health - 50
        time.sleep(2)
        print("You now have",health,"health.")
    if num >= 46 and num <= 48:
        print("You run into an experienced miner. He hands you some ores. ")
        return "experienced miner"
    if num == 49:
        if already_rich == False:
            print("You stumble into a giant cave, glowing with color.")
            time.sleep(2)
            print("The room is filled to the brim with gold coins and precious gemstones.")
            time.sleep(2)
            print("You have gained 10000 dollars!!!")
            money = money + 10000
            already_rich == True
        else:
            print("You entered the same cave as before. You exit.")
    if num >= 50 and num <= 53:
        print("You fall into a hole and try to get out.")
        time.sleep(2)
        print("You miss your turn, and you waste your time...")
        time.sleep(3)
        print("Scratch")
        time.sleep(3)
        print("Scratch")
        time.sleep(4)
        print("Scratch")
    if num >= 54 and num <= 56:
        if money - 50 > 0:
            print("Bats dive bomb you and take some of your coins.")
            time.sleep(2)
            print("You lost 50 coins.")
            time.sleep(2)
            print("You now have",money,"money.")
        elif money == 0:
            print("They dont find any money...")
            time.sleep(2)
            print("You still have 0 coins...")
        else:
            print("The bats take all of your money.")
            time.sleep(2)
            money = 0
            print("You have 0 coins.")
    if num >= 57 and num <= 59:
        print("")
    if num == 60:
        print("You find an ancient relic...")
        time.sleep(2)
        print("A portal opens...")
        time.sleep(2)
        print("You spot a dragon... BOSSFIGHT")
        time.sleep(2)
        print("---------------YOU HAVE ENTERED THE BOSSFIGHT-------------")
        time.sleep(2)
        print("Dragon attacks..")
        time.sleep(2)
        num = random.randint(1,3)

        if num == 1:
            print("The dragon missed his attack...")
            time.sleep(2)
            print("He ragequits...")
        if num == 2:
            print("A boulder crushes the dragon...")
            time.sleep(2)
            print("YOU WIN!")
        if num == 3:
            print("The dragon hits you with his fire attack.")
            time.sleep(2)
            print("You lose 99 health!!!")
            health = health - 99
            print("You now have",health,"health.")

def mine_iron(iron_ores, event):
    if event == "ores":
        iron_ores = iron_ores + 5
    elif event == "treasure":
        iron_ores = iron_ores + 15
    elif event == "experienced miner":
        iron_ores = iron_ores + 100
    return iron_ores
def mine_gold(gold_ores, event):
    if event == "ores":
        gold_ores = gold_ores + 3
    elif event == "treasure":
        gold_ores = gold_ores + 10
    elif event == "experienced miner":
        gold_ores = gold_ores + 50
    return gold_ores
def mine_diamonds(diamond_ores, event):
    if event == "ores":
        diamond_ores = diamond_ores + 1
    elif event == "treasure":
        diamond_ores = diamond_ores + 5
    elif event == "motherload":
        diamond_ores = diamond_ores + 100
    elif event == "experienced miner":
        diamond_ores = diamond_ores + 25
    return diamond_ores

def ending_message(iron_ores, gold_ores, diamond_ores, days_survived):
    print("")
    print("---------------- END ----------------")
    print("You survived", days_survived, "days.")
    time.sleep(2)
    print("You made it out with: ")
    time.sleep(2)
    print(iron_ores, "iron")
    time.sleep(2)
    print(gold_ores, "gold")
    time.sleep(2)
    print(diamond_ores, "diamond")
    time.sleep(2)
    print("After a long time, your journey has finally ended.")

#Gamestart

print("Welcome to MineTopia Simulator! Mine ores to get recources!")
time.sleep(2)
print("Be careful though, there are dangerous things in the caves.")
time.sleep(2)
days_survived = 0

# Initial resource counts
iron_ores = 1
gold_ores = 1
diamond_ores = 1
money = 0


while Player_is_alive:
    days_survived += 1
    
    total_resources = calculate_total_resources(iron_ores, gold_ores, diamond_ores)
    print("")
    print("---------------- Day",days_survived,"----------------")
    print("Iron Ores:",iron_ores,", Gold Ores:",gold_ores,", Diamond Ores:",diamond_ores,)

    #Check if the player needs more resources
    if need_more_resources(total_resources):
        print("You ran out of resources!")
        break

        # Go on a mining trip
    event = get_event()
    iron_ores = mine_iron(iron_ores, event)
    gold_ores = mine_gold(gold_ores, event)
    diamond_ores = mine_diamonds(diamond_ores, event)
    if health > 100:
        print("You have max health!")
        health = 100
    elif Leather_Armor == 1:
        if health > 150:
            print("You have max health!")
            health = 150
    elif Iron_Armor == 1:
        if health > 200:
            print("You have max health!")
            health = 200
    elif Forged_Armor == 1:
        if health > 500:
            print("You have max health!")
            health = 500

    if health <= 0:
        Player_is_alive = False
        break

    # Ask if the player wants to play again
    play_again = input("Do you want to continue mining? Do you want to visit the town? Y/N ")
    
    if play_again == 'N' or play_again == "n":
        print("")
        print("")
        print("")
        time.sleep(2)
        print("1. Buxy's Restaurant")
        time.sleep(2)
        print("2. Armor Shop")
        time.sleep(2)
        print("3. Dice of Doom")
        time.sleep(2)
        print("4. Duels")
        time.sleep(2)
        print("5. Sell ores")

        userInput = input("Where would you like to visit?")


        if(userInput == "1"):
            print("You entered Buxy's Restaurant.")
            time.sleep(2)
            print("You currently have",money,"dollars.")
            time.sleep(2)
            print("What would you like to order?")
            time.sleep(2)
            print("1. Chicken Wing... Heals 25 health... Costs 100 dollars...")
            time.sleep(3)
            print("2. Buxy Burger... Heals 75 health... Costs 200 dollars...")

            userInput = input("What would you like to buy?")

            if(userInput == "1"):
                if money >= 100:
                    print("You bought a Chicken wing. You healed 25 health!")
                    time.sleep(2)
                    health = health + 25
                    print("You now have",health,"health.")
                    money = money - 100
                    time.sleep(2)
                    print("You now have", money, "dollars.")
                else:
                    print("You can not afford this item.")
        
            if(userInput == "2"):
                if money >= 200:
                    print("You bought a Buxy Burger. You healed 75 health!")
                    time.sleep(2)
                    health = health + 75
                    print("You now have",health,"health.")
                    money = money - 200
                    time.sleep(2)
                    print("You now have", money, "dollars.")
                else:
                    print("You can not afford this item.")
        if(userInput == "2"):
            print("")
            print("")
            print("")
            print("Welcome to the Armor Shop!")
            time.sleep(2)
            print("You currently have",money,"dollars.")
            time.sleep(2)
            print("Here are the selection of Armor we have:")
            time.sleep(3)
            print("1. Leather Armor/Increases max health to 150/Costs 500 coins")
            time.sleep(5)
            print("1. Iron Armor/Increases max health to 200/Costs 1000 coins")
            time.sleep(5)
            print("1. Forged Armor/Increases max health to 500/Costs 5000 coins")
            time.sleep(5)

            userInput = input("Which Armor would you like to purchase?")

            if(userInput == "1"):
                if money >= 500:
                    print("You have bought the Leather Armor.")
                    Leather_Armor = 1
                elif Leather_Armor == 1:
                    print("You already own leather Armor.")
                else:
                    print("You dont have enough coins.")

            if(userInput == "2"):
                if money >= 1000:
                    print("You have bought the Iron Armor.")
                    Iron_Armor = 1
                elif Iron_Armor == 1:
                    print("You already own Iron Armor.")
                else:
                    print("You dont have enough coins.")

            if(userInput == "3"):
                if money >= 5000:
                    print("You have bought the Forged Armor.")
                    Forged_Armor = 1
                elif Forged_Armor == 1:
                    print("You already own Forged Armor.")
                else:
                    print("You dont have enough coins.")
        if(userInput == "3"):
            print("")
            print("")
            print("")
            print("Welcome... To the Fortune Room...")
            time.sleep(2)
            print("Would you like... to pay... 100 coins... to either get... 1000 coins... or lose 25 health???")

            userInput = input("1.Yes 2.No")

            if(userInput == "1"):
                if money >= 100:
                    print("You have rolled the dice of doom...")
                    num = random.randint(1,2)
                    money = money - 100
                
                    if num == 1:
                        print("You have recieved 1000 coins!!!")
                        money = money + 1000
                        time.sleep(2)
                        print("You now have", money, "dollars.")
                    if num == 2:
                        print("You have lost 25 health...")
                        health = health - 25
                        time.sleep(2)
                        print("You now have",health,"health.")
                
                else:
                    print("You cannot... afford to roll... the dice of doom... come back later...")
            if(userInput == "2"):
                print("You have exited the Fortune Room.")
        
        if(userInput == "4"):
            print("Welcome to the Duel Arena...")
            time.sleep(2)
            print("Every round, you have to guess the right number...")
            time.sleep(2)
            print("Which difficulty would you like to try?")
            time.sleep(2)
            print("1. Easy/ Reward: 1000 COINS")
            time.sleep(3)
            print("2. Normal/ Reward: 1500 COINS")
            time.sleep(3)
            print("3. Hard/ Reward: 2500 COINS")

            userInput = input("Which gamemode would you like to join?")

            if(userInput == "1"):
                num = random.randint(1,3)
                
                userInput = input("Enter a number from 1 to 3")

                if num == userInput:
                    print("You guessed the right number!")
                    money = money + 1000
                    time.sleep(2)
                    print("You earned 1000 coins!!")
                    time.sleep(2)
                    print("You now have",money,"coins.")
                else:
                    print("You guessed the incorrect number...")
            
            if(userInput == "2"):
                num = random.randint(1,5)
                
                userInput = input("Enter a number from 1 to 5")

                if num == userInput:
                    print("You guessed the right number!")
                    money = money + 1500
                    time.sleep(2)
                    print("You earned 2500 coins!!")
                    time.sleep(2)
                    print("You now have",money,"coins.")
                else:
                    print("You guessed the incorrect number...")
            
            if(userInput == "3"):
                num = random.randint(1,10)
                
                userInput = input("Enter a number from 1 to 10")

                if num == userInput:
                    print("You guessed the right number!")
                    money = money + 2500
                    time.sleep(2)
                    print("You earned 2500 coins!!")
                    time.sleep(2)
                    print("You now have",money,"coins.")
                else:
                    print("You guessed the incorrect number...")
        
        if(userInput == "5"):
            print("Welcome to the Humble Fish Pond!")
            time.sleep(2)
            print("Do some fun fishing!")

            userInput = input("1.Would you like to start fishing? 2. Sell fish...")

            if(userInput == "1"):
                print("You cast your rod...")
                num = random.randint(1,100)

                if num >= 1 and num <= 33:
                    print("You feel a slight nudge on your rod...")
                    time.sleep(2)
                    print("You pull... and get a MACKEREL")
                    time.sleep(2)
                    print("It is worth 100 coins")
                    fish_money_save = fish_money_save + 100
                if num >= 34 and num <= 50:
                    print("You feel a hard nudge on your rod...")
                    time.sleep(2)
                    print("You pull... and get a SAWFISH")
                    time.sleep(2)
                    print("It is worth 200 coins")
                    fish_money_save = fish_money_save + 200
                if num >= 51 and num <= 60:
                    print("You feel a violent pull on your rod..")
                    time.sleep(2)
                    print("You pull as hard as you can... and get a CRYSTAL FRILLED SHARK")
                    time.sleep(2)
                    print("It is worth 750 coins")
                    fish_money_save = fish_money_save + 750
                if num >= 61 and num <= 65:
                    print("You are almost pulled into the lake... you pull on your rod..")
                    time.sleep(2)
                    print("You pull as hard as you can... and get a MECHANOID SHARK")
                    time.sleep(2)
                    print("It is worth 1000 coins")
                    fish_money_save = fish_money_save + 1000
                if num >= 66 and num <= 70:
                    print("You fall into the lake but keep pulling... you feel the spiny plates of a creature...")
                    time.sleep(2)
                    print("You grab it and pull... and get a CYBORG KRAKEN")
                    time.sleep(2)
                    print("It is worth 9999 coins")
                    fish_money_save = fish_money_save + 9999
                if num == 99:
                    print("The creature pulls you into the river... you let go of the fishing rod but it pulls you with its tail...")
                    time.sleep(2)
                    print("it pulls you under the lake...")
                    time.sleep(2)
                    

        if(userInput == "5"):
            print("")
            print("")
            print("")
            print("Welcome to Minetopia! Here, you can sell your ores for money!")
            time.sleep(2)
            print("What would you like to sell?")
            time.sleep(2)

            userInput = input("1. Iron 2. Gold 3. Diamond")

            if(userInput == "1"):
                if iron_ores > 0:
                    print("You currently have,",iron_ores,"iron ores.")
                    money = money + iron_ores * 2
                    time.sleep(2)
                    print("You sold the iron ores for 2 dollars each. You now have", money, "dollars.")
                    iron_ores = 1
                    time.sleep(2)
            if(userInput == "2"):
                if gold_ores > 0:
                    print("You currently have,",gold_ores,"gold ores.")
                    money = money + gold_ores * 5
                    time.sleep(2)
                    print("You sold the gold ores for 5 dollars each. You now have", money, "dollars.")
                    gold_ores = 1
                    time.sleep(2)
            if(userInput == "3"):
                if diamond_ores > 0:
                    print("You currently have,",diamond_ores,"diamond ores.")
                    money = money + diamond_ores * 10
                    time.sleep(2)
                    print("You sold the diamond ores for 10 dollars each. You now have", money, "dollars.")
                    diamond_ores = 1
                    time.sleep(2)
            

ending_message(iron_ores, gold_ores, diamond_ores, days_survived)
