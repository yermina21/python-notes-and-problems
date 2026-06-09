def main ():
     while True:
        try:
            result = fuel(input("Fraction: "))
            print(result)
            break
        except (ValueError, ZeroDivisionError):
            pass

def fuel(value):
    #
        x, y = value.split("/")
     
        x = int(x)
        y = int(y)
        if x > y:
            raise ValueError
        z = x / y
        if z == 1:
            return "F"
        elif z == 0:
            return "E"
        else:
            return f"{round(z * 100)}%"

    

if __name__ == "__main__":
    main()
