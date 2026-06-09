import random

while True:
    try:
        n = int(input("Level: "))
        if n >= 1:
            number = random.randint(1, 10*n)
            g =int(input("Guess: "))
            if g < n:
                print("Too small!")
            elif g > n:
                print("Too Large!")
            else:
                print("Just right!")
            break
        
    except (TypeError, ValueError):
        continue