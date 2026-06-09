list = []
while True:
    try:
        text = input("Input: ")
        if text not in list:
          list.append(text)
    except KeyboardInterrupt:
        print()
        break
print(list)
if len(list) == 1:
    print(f"Adieu, adieu, to {"".join(list)}")
elif len(list) == 2:
    print(f"Adieu, adieu, to {" and ".join(list)}")
elif len(list) >= 3:
    start = ",".join(list[:-1])
    last = list[len(list)-1]
    print(f"Adieu, adieu, to {start} and {last}")


    
