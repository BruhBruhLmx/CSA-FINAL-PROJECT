import streamlit as st
import pandas as pd

st.set_page_config(page_title="Ghi Nhận Nhật Ký Ao Nuôi", layout="centered")

st.title("📝 TRANG GHI NHẬN NHẬT KÝ AO NUÔI")
st.caption("Thêm dữ liệu môi trường và sinh trưởng của tôm hàng ngày")

st.markdown("---")

with st.form(key="input_shrimp_form"):
    st.subheader("Điền thông số khảo sát ao nuôi:")
    
    dieu_kien = st.selectbox("Kịch bản nuôi ao:", ["Toi_Uu", "Mat_Do_Cao", "Mua_Lanh"])
    
    mat_do = st.number_input("Mật độ thả nuôi (con/m2):", min_value=10, max_value=500, value=150)
    doc = st.number_input("Số ngày nuôi - DOC (ngày):", min_value=1, max_value=150, value=30)
    nhiet_do = st.slider("Nhiệt độ nước (°C):", min_value=15.0, max_value=40.0, value=28.5, step=0.1)
    do_man = st.slider("Độ mặn nước (ppt):", min_value=0.0, max_value=50.0, value=15.0, step=0.1)
    do_ph = st.slider("Chỉ số độ pH:", min_value=0.0, max_value=14.0, value=7.8, step=0.1)
    thuc_an = st.number_input("Lượng thức ăn tiêu thụ (kg/ao):", min_value=0.0, max_value=1000.0, value=45.0)
    
    abw_thuc_te = st.number_input("Khối lượng tôm thực tế cân được - ABW (Gram/con):", min_value=0.0, max_value=50.0, value=5.2)

    submit_button = st.form_submit_button(label="💾 Lưu vào cơ sở dữ liệu")

if submit_button:
    new_data = {
        'Dieu_Kien_Nuoi': dieu_kien,
        'Mat_Do_con_m2': mat_do,
        'Ngay_Nuoi_DOC': doc,
        'Nhiet_Do_C': nhiet_do,
        'Do_Man_ppt': do_man,
        'Do_pH': do_ph,
        'Luong_Thuc_An_kg': thuc_an,
        'Khoi_Luong_Tom_ABW': abw_thuc_te
    }
    
    new_df = pd.DataFrame([new_data])
    
    new_df.to_csv('du_lieu_tom_the_bien_dong.csv', mode='a', header=False, index=False)
    
    st.success("🎉 Đã lưu dòng dữ liệu mới vào file 'du_lieu_tom_the_bien_dong.csv' thành công!")
    st.balloons() # Hiệu ứng bóng bay chúc mừng