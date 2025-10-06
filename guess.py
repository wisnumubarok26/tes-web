import random
  
animals = ["cat", "dog", "elephant", "giraffe", "lion",   "tiger", "bear", "wolf"]

print("Welcome to the Magic Animal Guessing Game!")

lives = 5
score = 0
   
while lives > 0:  
    
    animal = random.choice(animals)
    print(f"\nGuess the animal! It has {len(animal)} letters.")
    
    guess = input("Your guess: ").lower()

    if guess == animal:
        score += 1 
        print(f"Correct! The animal was {animal.upper()}")
        print(f"Score: {score}") 
        
    else:
        lives -= 1
        print(f"Wrong! The animal was {animal.upper()}")
        print(f"Lives left: {lives}")
           

print("\nGame Over!")

