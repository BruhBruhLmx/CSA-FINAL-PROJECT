import pandas as pd
import numpy as np

# Cài đặt mã ngẫu nhiên cố định để dữ liệu không thay đổi khi chạy lại
np.random.seed(10)
rows = []

# 🌟 ĐÃ CẬP NHẬT: Điều chỉnh hệ số để tôm lớn chuẩn mốc 120 ngày
dieu_kien_nuoi = {
    'Toi_Uu': {
        'mat_do': 150,       # 150 con/m2 (Mật độ vừa phải)
        'temp_min': 28.5, 'temp_max': 31.0, # Nhiệt độ ấm áp lý tưởng
        'he_so_lon': 0.014,  # Ngày 120 sẽ đạt kịch trần ~37.2 Gram (Size đại)
        'so_mu': 1.65
    },
    'Mat_Do_Cao': {
        'mat_do': 350,       # 350 con/m2 (Nuôi siêu thâm canh, cạnh tranh cao)
        'temp_min': 28.0, 'temp_max': 31.0, 
        'he_so_lon': 0.012,  # Ngày 120 đạt khoảng ~24 Gram (Tôm bị chững lớn)
        'so_mu': 1.58
    },
    'Mua_Lanh': {
        'mat_do': 150,       # 150 con/m2 
        'temp_min': 23.0, 'temp_max': 25.5, # Nhiệt độ thấp 
        'he_so_lon': 0.011,  # Ngày 120 đạt khoảng ~18 Gram (Lớn chậm nhất)
        'so_mu': 1.52
    }
}

# 🌟 ĐÃ SỬA: Tăng phạm vi sinh dữ liệu lên 120 ngày (range từ 1 đến 121)
for dk, params in dieu_kien_nuoi.items():
    for doc in range(1, 121): 
        # 1. Tạo các biến môi trường thay đổi theo điều kiện (X)
        temp = round(np.random.uniform(params['temp_min'], params['temp_max']), 1)
        salinity = round(np.random.uniform(15.0, 22.0), 1)
        ph = round(np.random.uniform(7.6, 8.2), 2)
        mat_do = params['mat_do']
        
        # Lượng thức ăn tự động tỷ lệ thuận với ngày nuôi (DOC)
        feed = (doc * 1.5) * (temp / 30.0) + np.random.uniform(-2, 2)
        feed = round(max(1.0, feed), 1)
        
        # 2. Tính toán Biến mục tiêu: Khối lượng tôm (y)
        nhieu = np.random.uniform(-0.3, 0.3)
        abw = 0.1 + (doc ** params['so_mu']) * params['he_so_lon'] + nhieu
        abw = round(max(0.1, abw), 2)
        
        rows.append([dk, mat_do, doc, temp, salinity, ph, feed, abw])

# Định danh các cột dữ liệu
columns = [
    'Dieu_Kien_Nuoi', 'Mat_Do_con_m2', 'Ngay_Nuoi_DOC', 
    'Nhiet_Do_C', 'Do_Man_ppt', 'Do_pH', 
    'Luong_Thuc_An_kg', 'Khoi_Luong_Tom_ABW'
]

# Xuất thành file CSV
df = pd.DataFrame(rows, columns=columns)
df.to_csv('du_lieu_tom_the_bien_dong.csv', index=False)

print(f"Đã tạo xong bộ dữ liệu mới! Tổng số dòng: {len(df)}")
print("--- TRỌNG LƯỢNG TÔM LỚN NHẤT Ở NGÀY 120 ---")
print(df.groupby('Dieu_Kien_Nuoi')['Khoi_Luong_Tom_ABW'].max())