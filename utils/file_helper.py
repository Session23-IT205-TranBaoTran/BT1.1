import os

def create_log_dir(dir_name):
    """
    Kiểm tra an toàn, nếu thư mục chưa tồn tại mới tiến hành tạo.
    Tránh gây sập ứng dụng bởi lỗi FileExistsError.
    """
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        # Có thể uncomment dòng dưới nếu muốn debug việc tạo thư mục
        # print(f"[DEBUG] Đã tạo thư mục lưu trữ: {dir_name}")