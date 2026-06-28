import streamlit as st

# Cấu hình tiêu đề tab trình duyệt
st.set_page_config(page_title="Hệ thống giám sát tôm", layout="wide")

# Tiêu đề chính giao diện web
st.title("🦐 ỨNG DỤNG THEO DÕI VÀ DỰ BÁO SINH TRƯỞNG TÔM THẺ CHÂN TRẮNG")
st.subheader("Dự án Khoa học dữ liệu cuối khóa - Lớp CSA")

st.markdown("---")

# Phần 1: Giới thiệu đề tài
st.header("📖 1. Tổng quan đề tài")
st.write("""
Dự án này tập trung phân tích tốc độ tăng trưởng khối lượng trung bình của tôm (ABW) 
dựa trên số ngày nuôi (DOC) và các yếu tố môi trường đầu vào như Nhiệt độ, Độ mặn, Độ pH, Lượng thức ăn...
Từ đó, ứng dụng tích hợp mô hình Học máy (Hồi quy tuyến tính đa biến) để hỗ trợ người nuôi tôm 
tối ưu hóa kịch bản nuôi ao, nâng cao năng suất và đưa ra dự báo chính xác.
""")

# Phần 2: Các chức năng chính
st.header("🛠️ 2. Các chức năng của hệ thống")
st.write("""
Bạn có thể sử dụng thanh menu bên trái để chuyển đổi giữa các trang tính năng:
- **Trang chủ (Home):** Giới thiệu tổng quan và định hướng nghiên cứu.
- **Phân tích dữ liệu (Data Analysis):** Khám phá tập dữ liệu thực tế, xem bảng số liệu và các biểu đồ tương quan (Line plot, Heatmap, Scatter plot).
- **Thêm dữ liệu (Input Record):** Giao diện biểu mẫu cho phép ghi nhận thêm nhật ký môi trường ao nuôi mới.
- **Dự báo (Prediction Analysis):** Trải nghiệm mô hình AI dự đoán cân nặng tôm trực tuyến dựa trên các thông số bạn nhập vào.
""")

# Phần 3: Bản quyền thực hiện
st.header("👤 3. Thông tin tác giả")
st.info("💡 **Học viên thực hiện:** Nguyễn Hoàng \n\n🎯 **Lớp:** CSA23")