print('NGUYEN NGOC CHI MSSV 245752021610164')
def benefit(t,n,k):
    #Tinh so tien nhan duoc sau k thang
    total_amount = n*((1 + t /100)**k)
    return total_amount
#Nhap lai suat, so von ban dau va so thang gui
t=float(input("Nhap lai suat tiet kiemt (t%/thang):"))
n=float(input("Nhap so von ban dau n:"))
k=float(input("Nhap so thang gui k:"))
#Tinh so tien nhan duoc va in ket qua
result = benefit(t,n,k)
print(f"So tien nhan duoc sau {k} thang la:{result:.2f} VND")
