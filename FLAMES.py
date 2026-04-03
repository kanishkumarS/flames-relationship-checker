import time as t

def FLAMES(count):
    fl = ['F', 'L', 'A', 'M', 'E', 'S']
    index = 0

    while len(fl) > 1:
        index = (index + count - 1) % len(fl)
        fl.pop(index)

    return fl[0]


print("\t\t\t* WELCOME TO FLAMES *\n")

x = input("Your name: ").lower().replace(" ", "")
y = input("Lover Name : ").lower().replace(" ", "")

m = x.upper()
n = y.upper()

print("\n" + "=*="*8 + " STEP 1 : REMOVE COMMON LETTERS " + "=*="*8 + "\n")

# Remove common letters (clean way)
x_list = list(x)
y_list = list(y)

for ch in x[:]:
    if ch in y_list:
        x_list.remove(ch)
        y_list.remove(ch)

t.sleep(2)

print("Your name:", *x_list)
print("Wishing name:", *y_list, "\n")

print("\n" + "=*="*9 + " STEP 2 : FLAMES COUNTING " + "=*="*9 + "\n")

Fc = len(x_list) + len(y_list)

t.sleep(2)
print("#FLAMES COUNT :", Fc)

t.sleep(2)
print("\n" + "=*="*9 + " STEP 3 : FLAMES OPERATION " + "=*="*9 + "\n")

if Fc == 0:
    print("**THERE IS NO FLAMES DEFINITION [!] TO THESE NAMES**")
else:
    ch = FLAMES(Fc)

    if ch == 'F':
        print(f"*FLAMES CONCLUDES THAT '{n}' AND '{m}' ARE BEST FRIENDS 👥")
    elif ch == 'L':
        print(f"*FLAMES CONCLUDES THAT '{n}' LOVES 💘 '{m}'")
    elif ch == 'A':
        print(f"*FLAMES CONCLUDES THAT '{n}' HAVE AFFECTION 💋 ON '{m}'")
    elif ch == 'M':
        print(f"*FLAMES CONCLUDES THAT '{n}' WILL MARRY 💍 '{m}'")
    elif ch == 'E':
        print(f"*FLAMES CONCLUDES THAT '{n}' HATES 😢 '{m}'")
    elif ch == 'S':
        print(f"*FLAMES CONCLUDES THAT '{n}' AND '{m}' ARE SIBLINGS 💔")