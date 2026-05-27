number_luky = 36
flap = 0 #f

for i in range (1,6):
    print(f"Lượt nhập thứ {i}: ")
    number = int(input("Nhập số của bạn "))
    if (number == number_luky):
         print("Chúc mùng!bạn đã trúng số may mắn")
         flap = 1
         break
    elif(number < number_luky):
          print("số bạn nhập bé hơn số may mắn")
    else:
        print("Số bạn nhập lớn hơn số may mắn")
if (flap == 0):
    print("Bạn nhập quá số lượt")
