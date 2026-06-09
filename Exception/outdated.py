wer = {
    "January": "01",
    "February": "02",
    "March": "03",
    "April": "04",
    "May": "05",
    "June": "06",
    "July": "07",
    "August": "08",
    "September": "09",
    "October": "10",
    "November": "11",
    "December": "12"
}

month = list(range(1,13))
day = list(range(1, 32))


while True:
    text = input("").capitalize()
    if "/" in text:
        x,y,z = text.split("/")
        if int(x) in month and int(y) in day:
            if int(x) <= 9 and int(y) <= 9:
                print(f"{z}-0{x}-0{y}")
                break
            else:
                print(f"{z}-{x}-{y}")
                break


    elif "," in text:
        a,b = text.split(",")
        a1,a2 =a.split(" ")
        if a1 in wer and int(a2) in day:
            if int(a2) <= 9:
                print(f"{b}-{wer[a1]}-0{a2}")
                break
            else:
                print(f"{b}-{wer[a1]}-{a2}")
                break

    else:
        continue

