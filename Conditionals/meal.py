def main():
    value = convert(input("what time is it? "))
    if 7 <=float(value)<= 8:
        print("breakfast")
    elif 12<=float(value)<= 13:
        print("lunch")
    elif 18<=float(value)<= 19:
        print("dinner")




def convert(time):
    x,y = time.split(":")
    x = int(x)
    y = int(y) /60
    z = x + y
    return(f"{z:.2f}")



if __name__ == "__main__":
    main()