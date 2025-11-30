import random

class Character:
    def __init__(self, name, character_class="Adventurer"):
        self.name = name
        self.character_class = character_class
        self.level = 1
        self.experience = 0
        
        # Base stats
        self._health = 100
        self._max_health = 100
        self._mana = 50
        self._max_mana = 50
        
        # Combat stats
        self.strength = 10
        self.defense = 10
        self.magic_power = 10
        
        # Inventory
        self.inventory = []
        self.gold = 100
    
    @property
    def health(self):
        return self._health
    
    @property
    def mana(self):
        return self._mana
    
    def take_damage(self, damage):
        actual_damage = max(1, damage - self.defense // 2)
        self._health -= actual_damage
        if self._health < 0:
            self._health = 0
        return f"{self.name} takes {actual_damage} damage! Health: {self._health}/{self._max_health}"
    
    def heal(self, amount):
        self._health += amount
        if self._health > self._max_health:
            self._health = self._max_health
        return f"{self.name} heals for {amount}! Health: {self._health}/{self._max_health}"
    
    def attack(self, target):
        damage = self.strength + random.randint(1, 6)  # Base damage + dice roll
        return target.take_damage(damage)
    
    def gain_experience(self, exp):
        self.experience += exp
        if self.experience >= self.level * 100:  # Level up threshold
            return self.level_up()
        return f"{self.name} gains {exp} experience!"
    
    def level_up(self):
        self.level += 1
        self.experience = 0
        
        # Increase stats
        self._max_health += 20
        self._max_mana += 10
        self.strength += 2
        self.defense += 2
        self.magic_power += 2
        
        # Restore health and mana
        self._health = self._max_health
        self._mana = self._max_mana
        
        return f"{self.name} leveled up! Now level {self.level}!"
    
    def display_stats(self):
        return f"""
            {self.name} the {self.character_class} (Level {self.level})
            Health: {self._health}/{self._max_health}
            Mana: {self._mana}/{self._max_mana}
            Strength: {self.strength} | Defense: {self.defense} | Magic: {self.magic_power}
            Experience: {self.experience}/{self.level * 100}
            Gold: {self.gold}
        """.strip()
    

class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, "Warrior")
        # Warriors have more health and strength
        self._max_health = 150
        self._health = 150
        self.strength = 15
        self.defense = 15
        self._rage_mode = False
    
    def berserker_rage(self):
        if not self._rage_mode:
            self._rage_mode = True
            self.strength += 10
            return f"{self.name} enters berserker rage! Strength increased!"
        return f"{self.name} is already in rage mode!"
    
    def shield_bash(self, target):
        if self._mana >= 10:
            self._mana -= 10
            damage = self.strength + self.defense
            return target.take_damage(damage)
        return f"{self.name} doesn't have enough mana!"

class Mage(Character):
    def __init__(self, name):
        super().__init__(name, "Mage")
        # Mages have more mana and magic power
        self._max_mana = 100
        self._mana = 100
        self.magic_power = 20
        self.strength = 8  # Lower physical strength
    
    def fireball(self, target):
        if self._mana >= 15:
            self._mana -= 15
            damage = self.magic_power + random.randint(5, 15)
            return target.take_damage(damage)
        return f"{self.name} doesn't have enough mana for fireball!"
    
    def heal_spell(self):
        if self._mana >= 20:
            self._mana -= 20
            heal_amount = self.magic_power + random.randint(10, 20)
            return self.heal(heal_amount)
        return f"{self.name} doesn't have enough mana for healing!"

# Test specialized classes
warrior = Warrior("Conan")
mage = Mage("Gandalf")

print(warrior.display_stats())
print(mage.display_stats())
print("\nSpecial abilities:")
print(warrior.berserker_rage())
print(mage.fireball(warrior))   
    

hero = Character("Aragorn", "Ranger")
enemy = Character("Orc Warrior", "Monster")
warrior = Warrior("Conan")

print(hero.attack(enemy))
print(warrior.attack(enemy))
#warrior.warrior_attack(enemy)
# print(hero.warrior_attack(enemy))