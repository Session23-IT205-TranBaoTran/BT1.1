from datetime import datetime, timedelta

def predict_eta(departure_str, distance_km, speed=60):
    """
    Tính toán thời gian dự kiến đến nơi (ETA).
    Trả về một đối tượng datetime.
    """
    # Ép chuỗi thời gian khởi hành thành đối tượng datetime chuyên dụng
    dep_time = datetime.strptime(departure_str, "%Y-%m-%d %H:%M:%S")
    
    # Tính số giờ cần thiết dựa trên vận tốc cố định
    hours_needed = distance_km / speed
    
    # Cộng thêm khoảng thời gian di chuyển vào thời gian khởi hành
    eta = dep_time + timedelta(hours=hours_needed)
    return eta