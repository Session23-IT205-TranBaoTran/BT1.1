from math import radians, cos, sin, asin, sqrt

def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Tính khoảng cách chính xác giữa 2 điểm trên mặt cầu (Trái Đất) 
    bằng công thức Haversine (đơn vị: km).
    """
    # Chuyển đổi tọa độ Độ (Degree) sang Radian
    lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])

    # Công thức Haversine
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    
    # Bán kính Trái Đất trung bình là 6371 km
    r = 6371
    return c * r