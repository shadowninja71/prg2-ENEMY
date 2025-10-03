class Enemy:
    def __init__(self, health: int, attack: int, name: str):
        self.health = health
        self.attack_power = attack
        self.name = name
    
    def attack_status(self, target: 'Enemy'):
        print(f"{self.name} attackerar {target.name}")

    def take_damage(self, damage):
        self.health -= damage
        print(f"{self.name} tar {damage} i skada och har {self.health} i liv kvar")

    def print_status(self):
        print(f"fiende med namnet {self.name} har {self.health} hp")

slime = Enemy(10, 5, "Slime")
goblin = Enemy(15, 7, "Goblin")
slime.print_status()
goblin.print_status()

goblin.attack_status(slime)
slime.take_damage(goblin.attack_power)
slime.print_status()