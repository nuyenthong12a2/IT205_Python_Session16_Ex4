# Phân tích thiết kế hàm 
# Hàm phụ trợ : find_patient_index (records , patient_id)
# Tên hàm : find_patient_index
# Input (Tham số ):
# records : list chứa các chuỗi hồ sơ bệnh nhan 
# patient_id : str mã bệnh nhân cần tìm 
# patient_id : str mã bệnh nhân cần tìm (đã được chuẩn hóa)
# Output : Int là vị trí (index) của hồ sơ trong danh sách nếu tìm thấy , ngược lại trả về -1

# Mô tả luồng xử lý 
# 1 Duyệt qua từng phần tử trong records bằng vòng lặp với chỉ số i 
# 2. Tách chuỗi vị trí i bằng ký tự - để lấy phần tử đầu tiên (Mã BN)
# 3. Nếu mã BN trùng với patient_id , lập tức trả về i 
# 4. Nếu duyệt hết danh sách không thấy , trả về -1

# Chức năng 1 : Display_records (records)
# Tên hàm : Display_records 
# Input (Tham số): records : List chứa các chuỗi hồ sơ bệnh nhân 
# Mô tả luồng xử lý 
# 1. Nếu độ dài của records bằng 0 , in thông báo "Hệ thôg hiện chưa có hồ sơ nào ." và kết thúc hàm 
# 2. Ngược lại , in tiêu đề bảng
# 3. Duyệt qua danh sách records , tách mỗi chuỗi thành các phần : ma_bn, ten_bn, nam_sinh, chan_doan 
# 4. In ra màn hình theo định dạng bảng căn lề bằng kỹ thuật f-string 

# Chức năng 2: add_patient (records)
# Tên hàm : add_patient 
# Input (Tham_số): records : list chứa các chuỗi hồ sơ bệnh nhân 
# Output (Trả về): None (Thay đổi trực tiếp trên list records truyền vào)
# Mô tả luồng xử lý 
# 1.Nhập ma_bn , chuẩn hóa : xóa khoảng trắng và viết hoa toàn bộ (replace (" " , "").upper)
# 2. Gọi hàm find_patient_index (records, ma_bn).Nếu kết quả khác -1 ,báo lỗi "Mã bệnh nhân đã tồn tại !" và dừng hàm 
# 3. Nhập ten_bn , thay thế dấu - thành khoảng trắng , chuẩn hóa viết hoa chữ cái đầu  mỗi từ (.title)
# 4 vòng lặp kiểm tra nam_sinh : Nhập vào ,check .isdigit() . Nếu đúng , chuyển sang kiểu số và kiểm tra điều kiện 1900 <=nam_sinh <=2026 .Nếu sai điều kiện,bắt nhập lại .
# 5.Nhập chan_doan , thay thế dấu - thành khoảng trắng , chuẩn hóa viết hoa chữ cái đầu tiên của chuỗi (.capitalize())
# 6. Dùng toán tử hoặc hàm nối chuỗi kết hợp dấu - để tạo chuỗi hồ sơ mới 
# 7. append() chuỗi vào records và in thông báo thành công 

# Chức năng 3 : Update_diagnosis (records)
# Tên hàm : update_diagnosis
# Input (Tham số): records : list chứa các chuỗi hồ sơ bệnh nhân 
# Output (Trả về) :None 
# Mô tả luồng xử lý (Pseudocode):
# 1. Nhập mã bệnh nhân cần cập nhật , chuẩn hóa giống chức năng 2
# 2. Gọi find_patient_index (records, ma_bn).Nếu trả về -1 , in lỗi không tìm thấy và dừng hàm 
# 3. Nếu tìm thấy vị trí idx ,tách chuỗi hồ sơ cũ thành list 4 thành phần để lấy Tên BN và chẩn đoán cũ hiển thị cho người dùng 
# 4. Nhập chuẩn đoán mới , xử lý thay thế dấu - thành khoảng trắng và chuẩn hóa .capitalize()
# 5. Cập nhật phần tử chuẩn đoán vị trí 
# 6. Ghép list lại thành chuỗi mới bằng dấu -

# Chức năng 4 : generate_age_report(records)
# Tên hàm: generate_age_reportInput (Tham số): records: list chứa các chuỗi hồ sơ bệnh nhân.Output (Trả về): None (In báo cáo ra màn hình).Mô tả luồng xử lý (Pseudocode):Khởi tạo 3 biến đếm: tre_em = 0, truong_thanh = 0, nguoi_cao_tuoi = 0.Duyệt qua từng hồ sơ trong records, tách chuỗi lấy thành phần năm sinh, ép kiểu sang int.Tính $Tuoi = 2026 - Nam\_sinh

def find_patient_index(records, patient_id):
    """
    Hàm phụ trợ tìm vị trí của bệnh nhân trong danh sách dựa trên Mã BN.
    Trả về index nếu tìm thấy, ngược lại trả về -1.
    """
    for i in range(len(records)):
        # Tách chuỗi lấy Mã BN ở vị trí đầu tiên
        current_id = records[i].split("-")[0]
        if current_id == patient_id:
            return i
    return -1


def display_records(records):
    """Chức năng 1: Xem danh sách hồ sơ bệnh án"""
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    for idx, record in enumerate(records, 1):
        parts = record.split("-")
        ma_bn = parts[0]
        ten_bn = parts[1]
        nam_sinh = parts[2]
        chan_doan = parts[3]
        
    
        print(f"{idx}. [{ma_bn}] {ten_bn:<20} | Năm sinh: {nam_sinh} | Chẩn đoán: {chan_doan}")
    print("--------------------------------------------------------------------------")


def add_patient(records):
    """Chức năng 2: Thêm hồ sơ bệnh nhân mới"""
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    

    ma_bn = input("Nhập mã bệnh nhân: ").strip().replace(" ", "").upper()
    

    if find_patient_index(records, ma_bn) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return


    ten_bn_raw = input("Nhập tên bệnh nhân: ")

    ten_bn = ten_bn_raw.replace("-", " ").strip()
  
    ten_bn = " ".join(ten_bn.split()).title()

  
    CURRENT_YEAR = 2026
    while True:
        nam_sinh_raw = input("Nhập năm sinh: ").strip()
        if nam_sinh_raw.isdigit():
            nam_sinh_val = int(nam_sinh_raw)
            if 1900 <= nam_sinh_val <= CURRENT_YEAR:
                nam_sinh = str(nam_sinh_val)
                break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")

    
    chan_doan_raw = input("Nhập chẩn đoán: ")
    chan_doan = chan_doan_raw.replace("-", " ").strip()
    chan_doan = " ".join(chan_doan.split()).capitalize()


    new_record = f"{ma_bn}-{ten_bn}-{nam_sinh}-{chan_doan}"
    records.append(new_record)
    
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new_record)


def update_diagnosis(records):
    """Chức năng 3: Cập nhật chẩn đoán theo Mã BN"""
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    ma_bn = input("Nhập mã bệnh nhân cần cập nhật: ").strip().replace(" ", "").upper()
    
    
    idx = find_patient_index(records, ma_bn)
    if idx == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {ma_bn}!")
        return
        

    parts = records[idx].split("-")
    ten_bn = parts[1]
    chan_doan_cu = parts[3]
    
    print(f"\nTìm thấy bệnh nhân: {ten_bn}")
    print(f"Chẩn đoán hiện tại: {chan_doan_cu}")
    
    chan_doan_moi_raw = input("Nhập chẩn đoán mới: ")
    chan_doan_moi = chan_doan_moi_raw.replace("-", " ").strip()
    chan_doan_moi = " ".join(chan_doan_moi.split()).capitalize()
    
  
    parts[3] = chan_doan_moi
    new_record = "-".join(parts)
    records[idx] = new_record
    
    print("\nCập nhật chẩn đoán thành công!")
    print("Dữ liệu mới được lưu:")
    print(new_record)


def generate_age_report(records):
    """Chức năng 4: Báo cáo phân loại theo độ tuổi"""
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    tre_em = 0
    truong_thanh = 0
    nguoi_cao_tuoi = 0
    CURRENT_YEAR = 2026
    
    for record in records:
        parts = record.split("-")
        nam_sinh = int(parts[2])
        tuoi = CURRENT_YEAR - nam_sinh
        
    
        if tuoi < 16:
            tre_em += 1
        elif tuoi <= 60:
            truong_thanh += 1
        else:
            nguoi_cao_tuoi += 1
            
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {nguoi_cao_tuoi} bệnh nhân")
    print("--------------------------------------")


def main():
    """Hàm main quản lý điều hướng menu chính của chương trình"""
  
    patient_records = [
        "BN001-Nguyen Van A-1985-Viem Phoi",
        "BN002-Tran Thi B-1990-Sot Xuat Huyet",
        "BN003-Le Van C-2015-Viem Phe Quan"
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("\nChức năng không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")



if __name__ == "__main__":
    main()