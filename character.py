class Character:
    
    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage
    
    def attack(self, target):
        target.health -= self.damage
        print(f"{self.name} attacks {target.name} for {self.damage} damage!")
        if target.health <= 0:
            print(f"{target.name} has been defeated!")

class Healer(Character):
    
    def __init__(self, name, health, damage, healing_power):
        super().__init__(name, health, damage)
        self.healing_power = healing_power

    def heal(self, target):
        target.health += self.healing_power
        print(f"{self.name} heals {target.name} for {self.healing_power} health!")

enemy = Character("Enemy", 100, 10)
player = Character("Player", 100, 20)

player.attack(enemy)
enemy.attack(player)
healer = Healer("Healer", 80, 5, 20)

healer.heal(player)