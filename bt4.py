

while True:
    try:
    
        user_input = input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
        
        quantity = int(user_input)

        if quantity <= 0:
            print("❌ LỖI: Vui lòng nhập số nguyên > 0!")
            continue

    
        break

    except ValueError:

        print("❌ LỖI: Vui lòng nhập một số nguyên hợp lệ!")

print(f"✅ Ghi nhận thành công: {quantity} nhân viên mới")