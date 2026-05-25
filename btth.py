raw_input = "   nGuyen vaN aN  ;  2004    "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == "1":
        print(f"\n[Dữ liệu gốc]: '{raw_input}'")
        
    elif choice == "2":
        parts = raw_input.split(";")
        full_name = parts[0].strip().title()
        birth_year = int(parts[1].strip())
        current_year = 2026
        age = current_year - birth_year
        
        print("\n--- KẾT QUẢ CHUẨN HÓA ---")
        print(f"Họ và tên: {full_name}")
        print(f"Tuổi     : {age} tuổi (Sinh năm {birth_year})")
        print("-------------------------")
        
    elif choice == "3":
        
        parts = raw_input.split(";")
        full_name = parts[0].strip().title()
        birth_year_str = parts[1].strip() 

        name_words = full_name.split()
        ho = name_words[0]

        ten_chinh = name_words[-1]
        ten_dem = " ".join(name_words[1:-1]) 

        char_ho = ho[0]
        char_ten_dem = "".join([word[0] for word in name_words[1:-1]])

        email_raw = f"{char_ho}{char_ten_dem}{ten_chinh}"
        email = f"{email_raw.lower()}@company.com"

        ma_id = f"{ten_chinh.upper()}{birth_year_str[-2:]}"

        print("\n" + "="*36)
        print(f"| {'THẺ THÀNH VIÊN CLB':^32} |")
        print("|" + "-"*34 + "|")
        print(f"| Họ & Tên: {full_name:<22} |")
        print(f"| Mã ID   : {ma_id:<22} |")
        print(f"| Email   : {email:<22} |")
        print("="*36)
        
    elif choice == "4":
        print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
        break
        
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")