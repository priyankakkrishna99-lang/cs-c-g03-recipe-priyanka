Recipe Idea Finder - Group CS-C-G03
# Name: PRIYANKA K
# GitHub: priyankakkrishna99-lang

recipes = {
    "tomato": "Tomato Rice - Tomato, Rice, Onion vaichu 20 min la seyyalam",
    "potato": "Potato Fry - Potato, Onion, Masala vaichu 25 min la seyyalam",
    "egg": "Egg Fried Rice - Egg, Rice, Onion vaichu 15 min la seyyalam",
    "chicken": "Chicken Biryani - Chicken, Rice, Onion vaichu 45 min la seyyalam",
    "onion": "Onion Dosa - Dosa Batter, Onion vaichu 15 min la seyyalam",
    "milk": "Paal Payasam - Milk, Rice, Sugar vaichu 30 min la seyyalam"
}

print("Hello! I am Recipe Idea Finder")
print("Unkitta irukura ingredient-a type pannu. Veliya vara 'bye' nu type pannu")

while True:
    q = input("You: ").lower()
    if q == "bye":
        print("Bot: Bye! Nalla samachu sapidu!")
        break
    found = False
    for key, ans in recipes.items():
        if key in q:
            print("Bot:", ans)
            found = True
    if not found:
        print("Bot: Sorry, antha ingredient ku recipe illa. Tomato / Potato / Egg try pannu")
