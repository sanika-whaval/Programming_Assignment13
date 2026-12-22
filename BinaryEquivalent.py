no = int(input("Enter a number: "))

binary = 0
place = 1

while no > 0:
    rem = no % 2
    binary = binary + rem * place
    place = place * 10
    no = no // 2

print("Binary equivalent:", binary)
