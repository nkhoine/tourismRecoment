import pandas as pd
import random

# Danh sách các dịch vụ
services = [
    "Vé máy bay", "Khách sạn 5 sao", "Khách sạn 4 sao", "Khách sạn 3 sao", "Homestay",
    "Xe đưa đón sân bay", "Thuê xe máy", "Spa & Massage", "Buffet tối", 
    "Tour trong ngày", "Vé khu vui chơi"
]

def generate_transaction():
    transaction = []
    
    # Random ra 1 con số từ 1 đến 100 để xác định nhóm khách hàng
    customer_type = random.randint(1, 100)
    
    if customer_type <= 30:
        # 1. Nhóm Sang trọng (30%)
        transaction.append("Vé máy bay")
        # Chọn KS 4 sao hoặc 5 sao
        transaction.append(random.choice(["Khách sạn 4 sao", "Khách sạn 5 sao"]))
        # Xác suất cao đặt xe đưa đón và các dịch vụ cao cấp
        if random.random() < 0.8: transaction.append("Xe đưa đón sân bay")
        if random.random() < 0.6: transaction.append("Spa & Massage")
        if random.random() < 0.7: transaction.append("Buffet tối")
        if random.random() < 0.4: transaction.append("Vé khu vui chơi")
            
    elif customer_type <= 70:
        # 2. Nhóm Phượt/Tiết kiệm (40%)
        # Chọn KS 3 sao hoặc Homestay
        transaction.append(random.choice(["Khách sạn 3 sao", "Homestay"]))
        # Xác suất cao thuê xe máy và đi tour
        if random.random() < 0.85: transaction.append("Thuê xe máy")
        if random.random() < 0.7: transaction.append("Tour trong ngày")
        if random.random() < 0.3: transaction.append("Vé máy bay") # Có thể đi xe khách nên xác suất thấp hơn
            
    else:
        # 3. Nhóm Tự do (30%) - Random từ 2 đến 4 dịch vụ bất kỳ
        num_services = random.randint(2, 4)
        transaction = random.sample(services, num_services)
        
    # Loại bỏ trùng lặp (nếu có) và trả về list
    return list(set(transaction))

# Tạo 10,000 giao dịch
num_transactions = 10000
data = []

for i in range(num_transactions):
    trans_id = f"T{str(i+1).zfill(5)}" # Tạo ID: T00001, T00002...
    trans_items = generate_transaction()
    
    # Định dạng dữ liệu: Transaction_ID, Services_List (nối bằng dấu phẩy)
    data.append([trans_id, ", ".join(trans_items)])

# Tạo DataFrame bằng Pandas
df = pd.DataFrame(data, columns=["Transaction_ID", "Services"])

# Hiển thị 5 dòng đầu tiên
print(df.head(10))

# Xuất ra file CSV để dùng cho bước làm sạch & phân tích
df.to_csv("tourism_transactions.csv", index=False, encoding='utf-8-sig')
print("\nĐã tạo thành công file 'tourism_transactions.csv'!")