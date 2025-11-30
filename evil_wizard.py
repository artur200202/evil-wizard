# Base Character class
class Character:
    def __init__(self, name, health, attack_power, character_class):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  
        self.character_class = character_class

    def attack(self, opponent):
        opponent.health -= self.attack_power
        print(f"{self.name} attacks {opponent.name} for {self.attack_power} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    def heal(self):
        self.health = self.max_health
        print(f"{self.name} is at full capacity {self.health}")

    def special_abilities(self,opponent):
        if self.character_class == 'warrior':
            power= int(input('what special abilities do you want to use? '))
            if power == 1:
                pass
            elif power == 2:
                pass
            else: 
                print('ivalid option')
        
        if self.character_class == 'mage':
            power = int(input("What speacial abilites do you want to use: : 1.Double arrow 2.Evade "))
            if power == 1:
               self.double_arrow(opponent)
            elif power == 2:
               self.evade(opponent)
            else:
                print('invalid option')
        if self.character_class == 'Archer':
          power= int(input("what special abilites do you want to use? : 1. Evade 2. Double Arrow " ))
          if power == 1:
              self.evade(opponent)
          elif power == 2:
              self.double_arrow(opponent)
          else:
              print('invalid option')
      
        if self.name == Paladin:
          power= input("what special abilites do you want to use? : 1.bonus damage  2. divine shield" )
          if power == 1:
              self.name.bonus_damage(opponent)
          elif power == 2:
              self.name.divine_shield(opponent)
          else:
              print('invalid option')
          
# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25, character_class='warrior')
    pass

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35, character_class= 'mage')

    def double_arrow(self, opponent ):
        self.attack_power = self.attack_power * 3
        self.attack(opponent)
        print(f"{self.name} has activated double arrow power.")
    def evade(self, opponent):
        opponent.attack_power = 5
        print(f"{self.name} has activated evade powers")
# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15, character_class='evil wizard')
    

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health= 130, attack_power=40, character_class="Archer")
    def evade(self, opponent):
        opponent.attack_power = 0
        print(f"{self.name} has activated evade powers")
    def double_arrow(self, opponent ):
        self.attack_power = self.attack_power *2
        self.attack(opponent)
        print(f"{self.name} has activated double arrow power.")
# Create Paladin class 
class Paladin(Character):
    def _init__(self,name):
        super().__init__(name, health=120, attack_power=20)
    def bonus_damage(self, opponent):
        self.attack_power= self.attack_power + 35
        self.attack(opponent)
        print(f"{self.name} has activated bonus damage power!")
    def divine_shield(self, opponent):
        opponent.attack_power = 0
        print(f"{self.name} has activated divine shield power!")
      
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") #Potential Class Add on
    print("4. Paladin")  #Potential Class Add on

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)  # Implement Archer class
    elif class_choice == '4':
        return Paladin(name)  # Implement Paladin class
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            player.special_abilities(wizard) # Implement special abilities
        elif choice == '3':
            player.heal()  # Implement heal method
        elif choice == '4':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"The wizard {wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()

