import random

class Enemy:
    def __init__(self, health: int, attack: int, name: str):
        self.health = health
        self.attack_power = attack
        self.name = name
        self.alive = True
    
    def attack_status(self, target: 'Enemy'):
        print(f"{self.name} attackerar {target.name}")

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} tar {damage} i skada och har {self.health} i liv kvar")
        if self.health <= 0:
            self.alive = False
            print(f"{self.name} är besegrad!")

    def print_status(self):
        print(f"fiende med namnet {self.name} har {self.health} hp")

slime = Enemy(10, 5, "Slime")
goblin = Enemy(15, 7, "Goblin")
steve = Enemy(20, 10, "Steve")
ender_man = Enemy(25, 12, "Ender Man")
creeper = Enemy(30, 15, "Creeper")
zombie = Enemy(20, 6, "Zombie")
skeleton = Enemy(20, 6, "Skeleton")
spider = Enemy(16, 5, "Spider")
witch = Enemy(26, 8, "Witch")
zombie_villager = Enemy(20, 6, "Zombie Villager")
drowned = Enemy(20, 6, "Drowned")
husk = Enemy(20, 6, "Husk")
stray = Enemy(20, 6, "Stray")
phantom = Enemy(20, 8, "Phantom")
pillager = Enemy(24, 7, "Pillager")
vindicator = Enemy(24, 13, "Vindicator")
evoker = Enemy(24, 6, "Evoker")
illusioner = Enemy(32, 8, "Illusioner")
ravager = Enemy(100, 18, "Ravager")
vex = Enemy(14, 7, "Vex")
blaze = Enemy(20, 6, "Blaze")
magma_cube = Enemy(16, 6, "Magma Cube")
ghast = Enemy(10, 17, "Ghast")
piglin = Enemy(16, 5, "Piglin")
piglin_brute = Enemy(50, 13, "Piglin Brute")
zombified_piglin = Enemy(20, 6, "Zombified Piglin")
hoglin = Enemy(40, 10, "Hoglin")
zoglin = Enemy(40, 10, "Zoglin")
strider = Enemy(20, 4, "Strider")
shulker = Enemy(30, 4, "Shulker")
guardian = Enemy(30, 8, "Guardian")
elder_guardian = Enemy(80, 8, "Elder Guardian")
silverfish = Enemy(8, 2, "Silverfish")
endermite = Enemy(8, 2, "Endermite")
wither_skeleton = Enemy(20, 8, "Wither Skeleton")
wither = Enemy(300, 17, "Wither")
end_dragon = Enemy(200, 15, "Ender Dragon")
warden = Enemy(500, 30, "Warden")
ravager = Enemy(100, 18, "Ravager")

enemies = [
    slime, goblin, steve, ender_man, creeper, zombie, skeleton, spider, witch,
    zombie_villager, drowned, husk, stray, phantom, pillager, vindicator, evoker,
    illusioner, ravager, vex, blaze, magma_cube, ghast, piglin, piglin_brute,
    zombified_piglin, hoglin, zoglin, strider, shulker, guardian, elder_guardian,
    silverfish, endermite, wither_skeleton, wither, end_dragon, warden
]

fighter1, fighter2 = random.sample(enemies, 2)

fighter1.print_status()
fighter2.print_status()

while fighter1.alive and fighter2.alive:
    fighter1.attack_status(fighter2)
    fighter2.take_damage(fighter1.attack_power)
    if not fighter2.alive:
        break
    fighter2.attack_status(fighter1)
    fighter1.take_damage(fighter2.attack_power)