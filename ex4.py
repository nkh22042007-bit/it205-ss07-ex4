# --- HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA DỮ LIỆU NHÂN SỰ ---

# Dữ liệu gốc từ hệ thống CRM cũ
raw_data = " rk-001; nguyen van a ;0987654321;sale | Rk-002; Tran Thi B; 0123-456-478 ; marketing | rK-003 ; le van C ; 0911abc123 ; IT "

# Danh sách toàn cục để lưu trữ dữ liệu sau khi đã chuẩn hóa sạch sẽ
cleaned_employee_list = []

while True:
    # 1. HIỂN THỊ MENU CHƯƠNG TRÌNH
    print("\n****** HỆ THỐNG QUẢN LÝ NHÂN SỰ ******")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("**************************************")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    # Bẫy 3: Nhập sai lựa chọn menu (ngoài phạm vi 1-4 hoặc nhập chữ)
    if choice not in ['1', '2', '3', '4']:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    # --- CHỨC NĂNG 1: HIỂN THỊ DỮ LIỆU GỐC ---
    if choice == '1':
        print(f"\n[DỮ LIỆU GỐC TỪ CRM]:\n{raw_data}")
        
    # --- CHỨC NĂNG 2: CHUẨN HÓA VÀ IN BÁO CÁO ---
    elif choice == '2':
        # Làm rỗng danh sách cũ để cập nhật mới tránh trùng lặp nếu bấm nhiều lần
        cleaned_employee_list = []
        
        # Tách từng nhân viên bằng dấu "|"
        employee_strings = raw_data.split("|")
        
        for emp_str in employee_strings:
            # Bỏ qua nếu chuỗi rỗng do vô tình có dấu gạch thừa
            if not emp_str.strip():
                continue
                
            # Tách các trường thông tin của nhân viên bằng dấu ";"
            fields = emp_str.split(";")
            
            # Đảm bảo đủ 4 trường dữ liệu tránh lỗi IndexError
            if len(fields) < 4:
                continue
                
            # Tiến hành chuẩn hóa từng trường
            emp_id = fields[0].strip().upper()
            emp_name = fields[1].strip().title()
            emp_dept = fields[3].strip().upper()
            
            # XỬ LÝ SỐ ĐIỆN THOẠI (Bẫy 1)
            raw_phone = fields[2].strip()
            phone_to_check = raw_phone
            
            # Kiểm tra nếu có dấu '+' ở đầu thì tạm thời cắt bỏ để kiểm tra số
            has_plus = False
            if raw_phone.startswith('+'):
                has_plus = True
                phone_to_check = raw_phone[1:]
            
            # Loại bỏ các dấu gạch ngang phân cách nếu có (ví dụ: 0123-456-478 thành 0123456478)
            phone_to_check = phone_to_check.replace("-", "")
            
            # Kiểm tra tính hợp lệ: Phải hoàn toàn là chữ số
            if phone_to_check.isdigit() and len(phone_to_check) > 0:
                # Nếu hợp lệ, tiến hành che 6 ký tự đầu, chỉ hiển thị 4 số cuối
                # (Lưu ý: phone_to_check lúc này đã sạch ký tự thừa)
                hidden_phone = "******" + phone_to_check[-4:]
            else:
                hidden_phone = "Invalid Format"
                
            # Lưu nhân viên đã chuẩn hóa vào danh sách tổng dưới dạng Dictionary
            employee_data = {
                "id": emp_id,
                "name": emp_name,
                "phone": hidden_phone,
                "dept": emp_dept
            }
            cleaned_employee_list.append(employee_data)
            
        # IN BÁO CÁO DẠNG BẢNG (Căn lề bằng f-string)
        print("\n" + "="*70)
        print(f"{'MÃ ID':<10} | {'HỌ VÀ TÊN':<20} | {'SỐ ĐIỆN THOẠI':<15} | {'PHÒNG BAN':<15}")
        print("="*70)
        for emp in cleaned_employee_list:
            print(f"{emp['id']:<10} | {emp['name']:<20} | {emp['phone']:<15} | {emp['dept']:<15}")
        print("="*70)
        
    # --- CHỨC NĂNG 3: TÌM KIẾM NHÂN VIÊN THEO ID ---
    elif choice == '3':
        # Kiểm tra xem hệ thống đã được chuẩn hóa dữ liệu ở chức năng 2 chưa
        if not cleaned_employee_list:
            print("\n[!] Hệ thống trống. Vui lòng chạy Chức năng 2 trước để chuẩn hóa dữ liệu!")
            continue
            
        search_id = input("Nhập mã nhân viên cần tìm: ")
        
        # Bẫy 2: Chuẩn hóa từ khóa tìm kiếm của người dùng (xóa khoảng trắng, đưa về chữ hoa)
        search_id_clean = search_id.strip().upper()
        
        # Biến cờ để kiểm tra xem có tìm thấy hay không
        found = False
        
        for emp in cleaned_employee_list:
            if emp['id'] == search_id_clean:
                # Nếu tìm thấy, in thông tin chi tiết dạng thẻ
                print("\n[KẾT QUẢ TÌM THẤY]:")
                print(f"-> Mã ID     : {emp['id']}")
                print(f"-> Họ và tên : {emp['name']}")
                print(f"-> Số ĐT     : {emp['phone']}")
                print(f"-> Phòng ban : {emp['dept']}")
                found = True
                break  # Tìm thấy rồi thì dừng vòng lặp
                
        if not found:
            print("\nKhông tìm thấy nhân viên")
            
    # --- CHỨC NĂNG 4: THOÁT CHƯƠNG TRÌNH ---
    elif choice == '4':
        print("\nThoát chương trình!")
        print("Cảm ơn đã sử dụng hệ thống HR Smart.")
        break