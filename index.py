# 1. Ask for user input -> ditto
# 2. create a dynamic url based on step one
# 3. Fetch the data from from the url in step two.
# 4. Convert the json to a dictionary
# 5. Print the part of the data you want to print, e.g. abilities

import requests

# Ask for user input
pokemon_character = input("What pokemon character do you want to get information on? ").lower()

# create dynamic url
req = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_character}")

def abilities(character, pokemon_character):
    # Print the abilities of the character in a presentable way
    print(f"{pokemon_character.capitalize()}'s Abilities")
    print("-" * 30)
    # loop through each ability
    for ability in character["abilities"]:
        # print the key and value of the data in that ability
        for key, value in ability.items():
            # If the data of the value of an ability is another dictionary then loop through it and print it presentabley
            if type(value) == dict:
                print(f"{key}:")
                    
                for key, ability in value.items():
                    print(f"\t{ability}")
                # If not just print the key and values normally
                else:
                    print(f"{key}: {value}")
                    
def stats(character, pokemon_character):
    # Print the character's stats
    print(f"{pokemon_character}'s stats:")
    print("-" * 30)
    
    # loop throuh each stat
    for stats in character["stats"]:
        # loop through each stat
        # print the stat name 
        print(f"{stats["stat"]["name"]}'s stats:")
        print("-" * 25)
        for key, value in stats.items():
            # to avoid printing the value of stats again
            if key != "stat":
                print(f"\t{key}: {value}") 

# check if that request is valid
if req.status_code == 200:
    # Fetch the data and convert to json
    character = req.json()    
    
    # Print abilities
    abilities(charcater)
    
    # Print stats
    stats(pokemon_character)
    
elif req.status_code == 404:
    print("That Pokémon does not exist.")  
              
elif req.status_code == 500:
    print("There was an error reaching the server")

else: 
    print(f"Something went wrong. Status code: {req.status_code}")
    
