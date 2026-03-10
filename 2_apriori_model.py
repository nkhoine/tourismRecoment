import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

print("Đang đọc và xử lý dữ liệu...")
df = pd.read_csv("tourism_transactions.csv")

# Tiền xử lý: Tách chuỗi thành list
dataset = df['Services'].apply(lambda x: [item.strip() for item in str(x).split(',')]).tolist()

# Chuyển đổi One-Hot Encoding
te = TransactionEncoder()
te_ary = te.fit(dataset).transform(dataset)
df_encoded = pd.DataFrame(te_ary, columns=te.columns_)

print("Đang chạy thuật toán Apriori...")
# Tìm tập phổ biến (min_support = 5%)
frequent_itemsets = apriori(df_encoded, min_support=0.05, use_colnames=True)

# Tạo luật kết hợp (min_confidence = 40%)
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.4)

# Lọc luật chất lượng (lift > 1)
rules = rules[rules['lift'] > 1].sort_values(by='confidence', ascending=False)

# --- BƯỚC QUAN TRỌNG: Làm sạch format để hiển thị lên Web ---
# Mặc định thư viện trả về dạng frozenset({'Vé máy bay'}), ta cần chuyển thành chuỗi 'Vé máy bay'
rules['antecedents'] = rules['antecedents'].apply(lambda x: ', '.join(list(x)))
rules['consequents'] = rules['consequents'].apply(lambda x: ', '.join(list(x)))

# Chỉ giữ lại các cột cần thiết cho Web App
final_rules = rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']]

# Lưu ra file CSV
final_rules.to_csv("tourism_rules.csv", index=False, encoding='utf-8-sig')
print("Đã xuất luật thành công ra file 'tourism_rules.csv'!")