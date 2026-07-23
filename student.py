name = input("enter your name:")
python = int(input("enter your python marks:"))
maths = int(input("enter your maths marks:"))
ai = int(input("enter your ai marks:"))
total = python + maths + ai
print(total)
average = total/3
print(average)
if average >=90:
    print("grade A")
elif average >=80:
    print("grade B")
elif average>=70:
    print("grade C")
elif average >=60:
          print("grade D")