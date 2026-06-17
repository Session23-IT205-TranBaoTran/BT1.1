from datetime import datetime
# Import tường minh từ các package nội bộ
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta

# Bộ dữ liệu chuyến xe từ tổng đài
shipments = [
    {
        "id": "TRK-001", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 10.8231, "to_lon": 106.6297, 
        "depart": "2026-06-10 08:00:00", 
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002", 
        "from_lat": 21.0285, "from_lon": 105.8542, 
        "to_lat": 16.0544, "to_lon": 108.2022, 
        "depart": "2026-06-10 09:30:00", 
        "deadline": "2026-06-10 15:00:00"
    },
]

def main():
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
    
    # 1. Khởi tạo an toàn thư mục logs bằng hàm tiện ích từ package utils
    create_log_dir("logs")
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
    print("-" * 75)
    
    # 2. Vòng lặp duyệt qua và xử lý từng chuyến xe
    for s in shipments:
        # Tính khoảng cách chính xác bằng công thức Haversine
        distance = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
        
        # Dự đoán thời gian cập bến (ETA)
        eta = predict_eta(s["depart"], distance)
        
        # Chuyển chuỗi deadline thành datetime để tiến hành so sánh logic toán tử
        deadline_dt = datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")
        
        # Biện luận trạng thái giao hàng trễ hay đúng hạn
        if eta <= deadline_dt:
            status = "AN TOÀN (Kịp tiến độ trước deadline)"
        else:
            # Lấy ra phần giờ của chuỗi deadline gốc để hiển thị cảnh báo sinh động giống mẫu
            deadline_time_str = s["deadline"].split(" ")[1]
            status = f"CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_time_str})"
            
        # In kết quả chuẩn định dạng Console đề bài mong muốn
        print(f"[CHUYẾN XE {s['id']}]")
        print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
        print(f" + Thời gian khởi hành: {s['depart']}")
        print(f" + Dự kiến cập bến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f" + Trạng thái: {status}")
        print()

    print("========================================================")

if __name__ == "__main__":
    main()