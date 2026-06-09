import random
def main():
    l =  get_level()
    g = generate_integer(l)

def get_level():
    while True:
        level = int(input("Level: "))
        try:
            if level >= 1:
                return level
        except ValueError:
            continue
    
def generate_integer(level):
    ans = []
    notans =[]

    while True:
        x = random.randint(1, level * 10)
        y = random.randint(1, level * 10)
        try: 
            if len(ans) + len (notans) == 3:
                break
            q = int(input(f"{x} + {y} = "))
            if q == x + y:
                ans.append(q)
                continue
            elif q != x + y:
                print("EEE")
                for _ in range(2):
                    if q != x + y:  
                       q = int(input(f"{x} + {y} = "))
                       print("EEE")  
                    else:
                        continue
                z = x + y 
                notans.append(z)  
                print(f"{x} + {y} = {z}")
                    
        except ValueError:
            continue 
    print(f"Score: {len(ans) - len(notans) + 1}")


if __name__ == "__main__":
    main()