counts = {}


try:
    while True:
        text = input("")
        if text in counts:
          counts[text] +=1
        else:
           counts[text] = 1
except KeyboardInterrupt:
   print()
        
for count in counts:
    print(f"{counts[count]} {count}")