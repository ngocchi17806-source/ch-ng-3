print("NGUYEN NGOC CHI MSV 245752021610164")
import math
def Tinh(R):
#Kiem tra gia tri ban kinh
    if R<=0:
        return "Ban kinh phai la so duong."
    else:
        #Tinh chu vi va dien tich
        chu_vi=2*math.pi*R
        dien_tich=math.pi*R**2
        return chu_vi, dien_tich
    #Nhap ban kinh tu nguoi dung
while True:
    try:
        R=float(input("Nhap ban kinh hinh tron:"))
        break
    except ValuaError:
         print("Vui long nhap mot so thuc duong.")
#Goi ham va in ket qua
ket_qua = Tinh(R)
if isinstance(ket_qua,str):
    print(ket_qua)
else:
    print("Chu vi hinh tron:",ket_qua[0])
    print("Dien tich hinh tron:",ket_qua[1])
            
