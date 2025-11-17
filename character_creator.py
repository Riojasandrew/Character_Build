# Welcome to the Character Creator!
# This will help you create a basic character 

print(f"============ RPG Character Creator ============")

# Let's start with the basics. What's your character's name?
name = input(f"Hello Stranger!, What's your name?")
race = input(f"Let me know what race you want to be? (Human, Elf, Dwarf, etc.): ")
# Now we will get the character's class.
character_class = input(f"Enter your class for the journery (Mage, Assassin, Warrior, etc)")

# give guide a name
guide_name = "AOI"
# Creating a inventory for character
inventory = []


# Now we will get your strength, dexterity, and intelligence stats
# we will tell the user about the point they have
print(f"You have 15 points to distribute between Strength, Dexterity, and Intelligence.")

# We will make a function to keep track of whether the user stayed within the points given
valid_input = False

# We will create a while not valid_input loop to keep asking the user for input until they give us valid input
while not valid_input:
    # now we will get the user's input for strength, dexterity, and intelligence
    strength = int(input(f"How many points for Strength? "))
    dexterity = int(input(f"How many points for Dexterity? "))
    intelligence = int(input(f"How many points for Intelligence? "))

    # total points used
    total_points = strength + dexterity + intelligence

    # Check if the total points used is greater than 15
    if total_points > 15:
        print(f"\nYou have used {total_points} points, which is more than the 15 points. \nPlease try again.")
    else:
        # If total points are less or equal to 15, continue the program
        valid_input = True

# Now we will display the character's information back to the user
print(f"Glad we got that sorted out! Here is your character's information!")
print(f"=============== Character Information ===============")
print(f"Name: {name}")
print(f"Race: {race}")
print(f"Class: {character_class}")
print(f"Strength: {strength}")
print(f"Dexterity: {dexterity}")
print(f"Intelligence: {intelligence}")
print(f"===================================================")

print(f"\nNow that we have gotten your information, you are ready to start your adventure!")
# Right here you can create your own story and where it starts!
print(f"=====================================================================")
print(f"Your adventure begins...\n {name}, you hear a voice calling out to you... your eyes slowly open finding yourself a dark cave.\n")
print(f"{name}!,*A mysterious voice calls out to you again*")
print(f"\nYou look around and see a figure standing in the shadows. The figure steps forward and says, 'You {name}, left and abandoned in this cave, but I have a task for you. \nYou were chosen as a hero.")
print(f"*The figure places its hand between it's chest* I am {guide_name}, and I will be your guide on this journey. \nI will help you find your way out of this cave, but first, you must complete a task for me. Deal with the dungeon and defeat the monster that lurks within. \nIf you succeed, I will reward you with a powerful weapon to aid you on your journey.")
print(f"\nFor now I will provide you with a sword, armor, and a health potion to help you in your journey. {guide_name}: The rest is up to you, {name}. Good luck!")
print(f"\n")

# Now we will add the items to the inventory
inventory.append("Sword")
inventory.append("Armor")
inventory.append("Health Potion")
# This will print the inventory to the user
print("Type 'inventory' to see your current inventory.")
# command will be used to check the inventory and other commands in the future
command = input("> ").lower()

# Check if the user typed 'inventory' and print the inventory if they did
if command == "inventory":
    print(f"\n=============== Inventory ===============")
    # This will loop through the inventory and print each item on a new line 
    for item in inventory:
        print(f"{item}")
    print(f"========================================")
# else statement to handle if the user did not type 'inventory'
else:
    print(f"\n You have ignored the inventory command, but you can always check it later by typing 'inventory'.")

print(f"You continue your journey..")