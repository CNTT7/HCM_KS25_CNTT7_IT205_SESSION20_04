"""
HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS
Thiết kế cấu trúc: Clean Code, PEP 8, Exception Handling và Logging toàn diện.
"""

import logging
import sys

# Cấu hình hệ thống Logging
logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
        logging.FileHandler("roster_app.log", encoding="utf-8"),
        logging.StreamHandler(sys.stdout)  # Hiển thị log trực tiếp lên console để dễ theo dõi
    ]
)

# Dữ liệu đội hình ban đầu từ API
roster_data = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]


def display_roster(roster_list: list) -> None:
    """
    In ra màn hình danh sách tuyển thủ hiện tại dưới dạng bảng chuẩn hóa.
    Bẫy lỗi dữ liệu thiếu trường status bằng giá trị 'Unknown'.
    """
    logging.info("Coach viewed the team roster.")
    
    if not roster_list:
        print("\nĐội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 80)
    
    for player in roster_list:
        player_id = player.get("player_id", "N/A")
        name = player.get("name", "Unknown")
        role = player.get("role", "Unknown")
        salary = player.get("salary", 0.0)
        
        # Bẫy 1 — Dữ liệu rỗng thiếu key 'status'
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"
            
        # Thêm nhãn [DỰ BỊ] nếu trạng thái là Benched
        display_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
        print(f"{player_id:<8} | {display_name:<20} | {role:<15} | {salary:,.1f}      | {status}")


def sign_player(roster_list: list) -> None:
    """
    Chiêu mộ thêm một tuyển thủ mới vào danh sách.
    Bẫy lỗi trùng ID, lương bằng chữ và lương âm.
    """
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()  # Bẫy 3: Chuẩn hóa mã rác
    
    if not player_id:
        print("Mã tuyển thủ không được để trống.")
        return

    # Kiểm tra trùng lặp ID
    for player in roster_list:
        if player.get("player_id") == player_id:
            print(f"\nLỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    # Vòng lặp bẫy lỗi nhập số lương hợp lệ
    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name.capitalize()}.")
    logging.info(f"Signed new player {name.capitalize()} with salary {salary}")


def update_player_status(roster_list: list) -> None:
    """
    Cập nhật mức lương mới hoặc thay đổi trạng thái thi đấu của một tuyển thủ.
    """
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    target_player = None
    for player in roster_list:
        if player.get("player_id") == player_id:
            target_player = player
            break
            
    if not target_player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {target_player['name']}")
    print(f"Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player.get('salary', 0.0):,}")
    print(f"Trạng thái hiện tại: {target_player.get('status', 'Unknown')}")
    
    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    if choice == "1":
        while True:
            try:
                new_salary_input = input("Nhập mức lương mới: ").strip()
                new_salary = float(new_salary_input)
                if new_salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    continue
                
                old_salary = target_player.get("salary", 0.0)
                target_player["salary"] = new_salary
                print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                break
            except ValueError:
                print("Lương phải là số hợp lệ. Vui lòng nhập lại.")
                
    elif choice == "2":
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        
        old_status = target_player.get("status", "Unknown")
        if status_choice == "1":
            target_player["status"] = "Active"
        elif status_choice == "2":
            target_player["status"] = "Benched"
        else:
            print("Lựa chọn trạng thái không hợp lệ.")
            return
            
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logging.info(f"Updated player {player_id} status from {old_status} to {target_player['status']}")


def calculate_actual_pay(player_dict: dict) -> float:
    """
    Hàm phụ trợ (Helper) tính toán số lương thực nhận dựa trên trạng thái thi đấu.
    Active nhận 100%, Benched nhận 50%.
    
    Args:
        player_dict (dict): Dictionary thông tin tuyển thủ.
    Returns:
        float: Số tiền lương thực nhận sau phân tách logic nghiệp vụ.
    """
    # Gặp bẫy thiếu key sẽ quăng lỗi KeyError lên hàm quản lý báo cáo xử lý
    salary = player_dict["salary"]
    status = player_dict.get("status", "Active")
    
    # Bẫy 2 — Giải quyết lỗi Logic Ẩn (Sử dụng công thức chuẩn chia đôi quỹ lương dự bị)
    if status == "Benched":
        return salary * 0.5
    return salary


def generate_payroll_report(roster_list: list) -> None:
    """
    Xuất báo cáo quỹ lương chi tiết hàng tháng của toàn đội hình.
    Ứng dụng try...except KeyError phòng chống lỗi thiếu key từ API.
    """
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 80)
    
    total_payroll = 0.0
    has_error = False
    
    for player in roster_list:
        try:
            player_id = player.get("player_id", "N/A")
            name = player.get("name", "Unknown")
            status = player.get("status", "Unknown")
            salary = player["salary"]  # Ép ném lỗi KeyError nếu thiếu trường lương
            
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            
            print(f"{player_id:<8} | {name:<15} | {status:<10} | {salary:,.1f}      | {actual_pay:,.1f}")
        except KeyError as e:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(f"Missing key while generating payroll report: {str(e)}")
            has_error = True
            break
            
    print("-" * 80)
    if has_error:
        print("Tổng quỹ lương hàng tháng: 0.0")
    else:
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")


def main():
    """
    Hàm khởi chạy và điều hướng hệ thống menu chính.
    """
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_roster(roster_data)
        elif choice == "2":
            sign_player(roster_data)
        elif choice == "3":
            update_player_status(roster_data)
        elif choice == "4":
            generate_payroll_report(roster_data)
        elif choice == "5":
            print("Đang thoát hệ thống. Tạm biệt huấn luyện viên!")
            logging.info("System shut down successfully.")
            break
        else:
            # Bẫy 2: Nhập sai lựa chọn menu ngoài phạm vi 1-5
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")
            logging.warning("Invalid menu choice selected.")


if __name__ == "__main__":
    main()
    