import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title="Dự Báo Sinh Trưởng Tôm", layout="centered")

st.title("🔮 TRANG DỰ BÁO KHỐI LƯỢNG TÔM (ABW)")
st.caption("Ứng dụng mô hình Random Forest AI để dự đoán trọng lượng tôm trực tuyến")

st.markdown("---")

@st.cache_resource
def load_my_model():
    with open('shrimp_model.pkl', 'rb') as file:
        return pickle.load(file)

try:
    model = load_my_model()
    st.success("✅ Đã kết nối với Shrimp Growth Tracker")
except Exception as e:
    st.error(f"❌ Không tìm thấy file mô hình hoặc file lỗi. Hãy chạy lại Notebook Bước 1 nhé!")
    st.stop()

st.markdown("### Đặt thông số giả định cho ao nuôi của bạn:")

col1, col2 = st.columns(2)

with col1:
    dieu_kien = st.selectbox("Chọn kịch bản nuôi ao:", ["Tối ưu (Toi_Uu)", "Mật độ cao (Mat_Do_Cao)", "Mùa lạnh (Mua_Lanh)"])
    mat_do = st.number_input("Mật độ nuôi (con/m2):", min_value=10, max_value=500, value=120)
    doc = st.slider("Số ngày nuôi - DOC (ngày):", min_value=1, max_value=120, value=45)

with col2:
    nhiet_do = st.slider("Nhiệt độ nước (°C):", min_value=20.0, max_value=35.0, value=29.0, step=0.5)
    do_man = st.slider("Độ mặn nước (ppt):", min_value=5.0, max_value=40.0, value=18.0, step=0.5)
    do_ph = st.slider("Độ pH của nước:", min_value=6.5, max_value=9.0, value=7.9, step=0.1)

thuc_an = st.number_input("Lượng thức ăn cho ăn hàng ngày (kg):", min_value=0.0, max_value=500.0, value=60.0)


dk_mat_do_cao, dk_mua_lanh, dk_toi_uu = 0, 0, 0

if dieu_kien == "Mật độ cao (Mat_Do_Cao)":
    dk_mat_do_cao = 1
elif dieu_kien == "Mùa lạnh (Mua_Lanh)":
    dk_mua_lanh = 1
else:
    dk_toi_uu = 1

input_features = pd.DataFrame([{
    'Mat_Do_con_m2': mat_do,
    'Ngay_Nuoi_DOC': doc,
    'Nhiet_Do_C': nhiet_do,
    'Do_Man_ppt': do_man,
    'Do_pH': do_ph,
    'Luong_Thuc_An_kg': thuc_an,
    'Dieu_Kien_Nuoi_Mat_Do_Cao': dk_mat_do_cao,
    'Dieu_Kien_Nuoi_Mua_Lanh': dk_mua_lanh,
    'Dieu_Kien_Nuoi_Toi_Uu': dk_toi_uu
}])

st.markdown("---")

if st.button("🚀 BẮT ĐẦU DỰ BÁO AI", type="primary"):
    luong_an_toi_da_sinh_hoc = (doc * 1.5) * (nhiet_do / 30.0) * 2.0 + 10.0
    
    input_features_safe = input_features.copy()
    
    thuc_an_an_toan = min(float(thuc_an), luong_an_toi_da_sinh_hoc)
    
    input_features_safe['Luong_Thuc_An_kg'] = thuc_an_an_toan
    
    prediction = model.predict(input_features_safe)
    abw_du_bao = prediction[0]
    
    if abw_du_bao < 0:
        abw_du_bao = 0.0
        
    st.metric(
        label="Khối lượng trung bình dự kiến của tôm (ABW):", 
        value=f"{abw_du_bao:.2f} Gram/con"
    )
    
    if thuc_an > luong_an_toi_da_sinh_hoc:
        st.warning(
            f"⚠️ Cảnh báo: Lượng ăn {thuc_an}kg là phi thực tế ở Ngày {doc}. "
            f"Hệ thống đã tự động điều chỉnh về mức trần sinh học ({thuc_an_an_toan:.1f}kg) để đảm bảo AI dự báo chính xác."
        )
        st.info(
            f"💡 Dự báo: Ở ngày thứ {doc} với lượng ăn hợp lý {thuc_an_an_toan:.1f}kg, "
            f"1 kg tôm sẽ đạt khoảng {int(1000/abw_du_bao) if abw_du_bao > 0 else 0} con."
        )
    else:
        st.info(
            f"💡 Dự báo: Ở ngày thứ {doc} with lượng ăn {thuc_an}kg, "
            f"1 kg tôm sẽ đạt khoảng {int(1000/abw_du_bao) if abw_du_bao > 0 else 0} con."
        )