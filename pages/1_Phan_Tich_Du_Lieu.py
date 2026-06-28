import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Phân Tích Dữ Liệu Ao Nuôi", layout="wide")

st.title("📊 TRANG PHẦN TÍCH TẬP DỮ LIỆU (EDA)")
st.caption("Khám phá mối quan hệ giữa các yếu tố môi trường và khối lượng tôm")

st.markdown("---")

df = pd.read_csv('du_lieu_tom_the_bien_dong.csv')

st.header("📋 1. Bảng số liệu nhật ký ao nuôi")
st.write("Dưới đây là tập dữ liệu thực tế thu thập từ các ao nuôi tôm thẻ chân trắng:")

st.dataframe(df, use_container_width=True)


st.markdown("---")

st.header("📈 2. Biểu đồ trực quan hóa đa chiều")
st.write("Hệ thống hiển thị xu hướng tăng trưởng, bản đồ tương quan và phân phối thức ăn:")

figure, axes = plt.subplots(1, 3, figsize=(18, 5.5))

df_pivot = df.pivot_table(
    index='Ngay_Nuoi_DOC', 
    columns='Dieu_Kien_Nuoi', 
    values='Khoi_Luong_Tom_ABW',
    aggfunc='mean'
)
df_pivot.plot.line(
    ax=axes[0], 
    title='Tốc độ tăng trưởng khối lượng tôm (ABW)',
    xlabel='Số ngày nuôi (DOC)',
    ylabel='Khối lượng trung bình (Gram/con)'
)
axes[0].legend(title='Kịch bản nuôi ao')


ma_tran_tuong_quan = df.drop(columns=['Dieu_Kien_Nuoi']).corr()
im = axes[1].imshow(ma_tran_tuong_quan, cmap='coolwarm', vmin=-1, vmax=1)

cac_cot = ma_tran_tuong_quan.columns
axes[1].set_xticks(range(len(cac_cot)))
axes[1].set_yticks(range(len(cac_cot)))
axes[1].set_xticklabels(cac_cot, rotation=45, ha='right')
axes[1].set_yticklabels(cac_cot)

for i in range(len(cac_cot)):
    for j in range(len(cac_cot)):
        axes[1].text(j, i, f"{ma_tran_tuong_quan.iloc[i, j]:.2f}", 
                     ha="center", va="center", color="black", fontweight='bold')

figure.colorbar(im, ax=axes[1])
axes[1].set_title('Bản đồ nhiệt tương quan các biến số', fontweight='bold', pad=10)


df.plot.scatter(
    ax=axes[2], 
    x='Luong_Thuc_An_kg',
    y='Khoi_Luong_Tom_ABW',
    c='Ngay_Nuoi_DOC',     
    cmap='viridis',        
    title='Mối quan hệ giữa Thức ăn và Khối lượng',
    xlabel='Lượng thức ăn tiêu thụ hàng ngày (kg/ao)',
    ylabel='Khối lượng tôm (Gram/con)'
)

plt.tight_layout()

st.pyplot(figure)