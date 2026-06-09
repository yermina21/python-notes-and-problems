import random
import sys
from pyfiglet import Figlet

if len(sys.argv) == 1:
    text = input("Input: ")
    fonts = Figlet().getFonts()
    nedi = random.choice(fonts)
    f = Figlet(font=nedi)
    print(f.renderText(text))
elif len(sys.argv) == 3:
    if sys.argv[1] == "-f" or sys.argv[1] == "-font":
        text = input("Input: ")
        f = Figlet(font=sys.argv[2])
        print(f.renderText(text))
else:
    sys.exit("Invalid usage")
