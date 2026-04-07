import random
user_input = input("Choisissez entre pierre, papier ou ciseaux: ").lower()
print("Vous avez choisi: ", user_input)

options = ["pierre", "papier", "ciseaux"]

select_random = random.choice(options)
print("L'ordinateur a choisi: ", select_random)

if user_input == select_random:
    print("Egalité!")
elif (user_input == "pierre" and select_random == "ciseaux") or (user_input == "papier" and select_random == "pierre") or (user_input == "ciseaux" and select_random == "papier"):
    print("Vous avez gagné!")
else:
    print("L'ordinateur a gagné!")