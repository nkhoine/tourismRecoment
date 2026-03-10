import streamlit as st
import pandas as pd

# 1. Cấu hình trang Web
st.set_page_config(page_title="Hệ thống Gợi ý Du lịch", page_icon="🏝️", layout="wide")

# 2. Hàm tải dữ liệu (dùng cache để web chạy nhanh hơn)
@st.cache_data
def load_data():
    try:
        rules_df = pd.read_csv("tourism_rules.csv")
        return rules_df
    except FileNotFoundError:
        st.error("Không tìm thấy file tourism_rules.csv. Hãy chạy file 2_apriori_model.py trước!")
        return pd.DataFrame()

rules = load_data()

# 3. Giao diện Header
st.title("🏝️ Hệ Thống Gợi Ý Combo Du Lịch Thông Minh")
st.markdown("""
Ứng dụng sử dụng thuật toán **Apriori (Association Rules)** để phân tích hành vi mua sắm của khách hàng.
Dựa trên các dịch vụ bạn đã chọn, hệ thống sẽ dự đoán và gợi ý các dịch vụ bạn có khả năng mua kèm cao nhất.
""")
st.divider()

if not rules.empty:
    # 4. Lấy danh sách tất cả các dịch vụ độc nhất để đưa vào Dropdown
    # Tách các chuỗi có dấu phẩy và gom lại thành 1 list duy nhất
    all_services = set()
    for item in rules['antecedents'].str.split(', '):
        all_services.update(item)
    all_services = sorted(list(all_services))

    # 5. Khu vực tương tác của người dùng
    st.subheader("🛒 Giỏ hàng của bạn")
    selected_services = st.multiselect(
        "Bạn đang lên kế hoạch đặt các dịch vụ nào?", 
        options=all_services,
        placeholder="Chọn dịch vụ (VD: Vé máy bay, Homestay...)"
    )

    # 6. Logic xử lý Gợi ý
    if selected_services:
        st.subheader("✨ Gợi ý dành riêng cho bạn")
        
        # Chuyển lựa chọn của người dùng thành chuỗi có dấu phẩy để so sánh
        # (Ở mức độ đồ án cơ bản, ta xét trường hợp antecedents chứa các dịch vụ người dùng chọn)
        user_selection_set = set(selected_services)
        
        recommendations = []
        
        for index, row in rules.iterrows():
            rule_antecedents = set(row['antecedents'].split(', '))
            # Nếu tập dịch vụ người dùng chọn khớp với tập điều kiện (antecedents) của luật
            if rule_antecedents.issubset(user_selection_set):
                recommendations.append({
                    'Gợi ý mua thêm': row['consequents'],
                    'Độ tin cậy (Confidence)': f"{row['confidence']*100:.1f}%",
                    'Sức mạnh luật (Lift)': round(row['lift'], 2)
                })
        
        # 7. Hiển thị kết quả
        if recommendations:
            # Chuyển list dict thành DataFrame để hiển thị bảng cho đẹp
            rec_df = pd.DataFrame(recommendations)
            
            # Xóa các gợi ý trùng lặp và giữ lại cái có Confidence cao nhất
            rec_df = rec_df.drop_duplicates(subset=['Gợi ý mua thêm']).head(5)
            
            st.success("Dựa trên giỏ hàng, nhiều khách hàng khác cũng đã đặt các dịch vụ sau:")
            st.table(rec_df)
            
            st.info("💡 **Giải thích thuật ngữ:**\n"
                    "- **Độ tin cậy**: Xác suất khách hàng sẽ mua thêm dịch vụ này.\n"
                    "- **Sức mạnh luật (Lift)**: Lift càng cao > 1, hai dịch vụ càng có mối liên hệ mật thiết.")
        else:
            st.warning("Hệ thống chưa tìm thấy dữ liệu kết hợp phù hợp với lựa chọn này. Thử chọn thêm dịch vụ khác nhé!")
            
    else:
        st.info("👈 Hãy chọn ít nhất một dịch vụ ở thanh bên trên để nhận gợi ý.")