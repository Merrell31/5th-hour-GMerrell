#Name: Gavin Merrell
#Class: 5th Hour
#Assignment: Semester Project 1

import random


#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterward.

# 5. Repeat steps 2-5 until one of the characters is dead.


#"Dragon": {
    #"HP": 127,
    #"Init": 2,
    #"AC": 18,
    #"AtkMod": 7,
    #"Damage": random.randint(1, 10) + random.randint(1, 10) + random.randint(1, 8) + 4''
#"Gale" : {
    #"HP" : 32,
    #"Init" : 1,
    #"AC" : 14,
    #"AtkMod": 6,
    #"Damage" : random.randint(1,10) + random.randint(1,10),



d20 = random.randint(1,20)
d20_enemy = random.randint(1,20)





gale = partyDict["Gale"]
dragon = enemyDict["Dragon"]

galeInit = random.randint(1,20) + gale["Init"]
dragonInit = random.randint(1,20) + dragon["Init"]

print("Gale Initiative:", galeInit)
print("Dragon Initiative:", dragonInit)

if galeInit >= dragonInit:
    turns = ["Gale", "Dragon"]
else:
    turns = ["Dragon", "Gale"]

print(turns[0], "attacks first!")
print()

roundNum = 1

while gale["HP"] > 0 and dragon["HP"] > 0:
    print("Round", roundNum)

    for name in turns:
        if name == "Gale":
            attacker = gale
            target = dragon
            damage = random.randint(1,10) + random.randint(1,10)
        else:
            attacker = dragon
            target = gale
            damage = random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4

        roll = random.randint(1,20)

        if roll == 20:
            damage = damage * 2
            print(name, "gets a critical hit!")
        elif roll == 1 or roll + attacker["AtkMod"] < target["AC"]:
            damage = 0
            print(name, "misses!")
        elif roll + attacker["AtkMod"] >= target["AC"]:
            damage = damage

        target["HP"] = max(0, target["HP"] - damage)

        print(name, "deals", damage, "damage")
        print("Gale HP:", gale["HP"])
        print("Dragon HP:", dragon["HP"])
        print()

        if target["HP"] <= 0:
            print(name, "wins!")
            break

    roundNum += 1
