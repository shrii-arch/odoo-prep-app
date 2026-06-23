import random

# 1. OUR OWN DATABASE: A local list of coding ideas (No internet required!)
ideas_pool = [
    "Build a simple calculator that adds and subtracts.",
    "Create a text-based adventure game where the user makes choices.",
    "Write a script that counts the number of words in a sentence.",
    "Make a digital dice roller that prints a number from 1 to 6.",
    "Build a simple alarm clock countdown timer script.",
    "Create a password generator that mixes letters and numbers."
]

# 2. Ask the user for a number
user_input = input("How many project ideas do you want to see? (Choose 1, 2, or 3): ")

# 3. INPUT VALIDATION: Check if the input is a safe number
if user_input not in ["1", "2", "3"]:
    print("❌ Error: Invalid input! You must type exactly 1, 2, or 3.")
else:
    count = int(user_input)
    print(f"\nSelecting {count} random project idea(s) for you...\n")
    
    # 4. Grab random unique items from our local database pool
    selected_ideas = random.sample(ideas_pool, count)
    
    # 5. Loop to print out the final selections cleanly
    for i in range(count):
        print(f"Idea #{i+1}: {selected_ideas[i]}")
