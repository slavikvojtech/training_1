
# Name validation

while True:
    name = input("Enter your name: ").strip()
    if name.isalpha() and len(name) >= 3:
        print(" Welcome ", name)
        break
    else:
        print(" Please write a name with at least 3 letters and only letters")


# Age Validation
while True:
    age = input("Enter your age: ").strip()
    if age.isdigit() and (1 <= int(age) <= 120):
        break
    print(" Please writ number between 1 and 120")


if int(age) < 18:
    print(" You are adult - GO AWAY ! ")
else:
    print(" You are adult - Welcome ")
