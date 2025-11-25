# Ham cong 2 so
def add(x, y):
    return x + y
# Ham tru 2 so
def subtract(x, y):
    return x - y
# Ham nhan 2 so
def multiply(x, y):
    return x * y
# Ham chia 2 so
def divide(x, y):
    return x / y
print("Select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
# Nhap lua chon tu nguoi dung
choice = input("Nhap lua chon(1/2/3/4):")
num1 = int(input("Nhap so thu nhat: "))
num2 = int(input("Nhap so thu hai: "))
if choice == '1':
   print(num1,"+",num2,"=", add(num1,num2))
elif choice == '2':
   print(num1,"-",num2,"=", subtract(num1,num2))
elif choice == '3':
   print(num1,"*",num2,"=", multiply(num1,num2))
elif choice == '4':
   print(num1,"/",num2,"=", divide(num1,num2))
else:
   print("Nhap khong hop le")
