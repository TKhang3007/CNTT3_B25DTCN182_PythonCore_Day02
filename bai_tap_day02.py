orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]

# Bai 1
total_revenue = 0
vip_order_count = 0
list_order = []
is_suspicious = False
max_order = orders[0]
min_order = orders[0]

for order in orders:
    total_revenue += order.get('price')
    if order.get('price') >= 15000000:
        vip_order_count += 1
    if order.get('price') > 50000000:
        list_order.append(order)
        is_suspicious = True

for order in orders:
    if order.get('price') > max_order.get('price'):
        max_order = order
    if order.get('price') < min_order.get('price'):
        min_order = order

print(f'Tong doanh thu: {total_revenue:,} VND')
print(f'So don hang VIP (>= 15tr): {vip_order_count} don')
print(f'Don hang gia tri CAO NHAT: {max_order['id']} - {max_order['name']} ({max_order['price']:,} VND)')
print(f'Don hang gia tri THAP NHAT: {min_order['id']} - {min_order['name']} ({min_order['price']:,} VND)')
for order in list_order:
    print(f'CANH BAO RUI RO: Phat hien don {order['id']} co gia tri {order['price']:,} VND > 50tr!')
if is_suspicious:
    print('KET LUAN CAM CO: Co is_suspicious = True')
else:
    print('KET LUAN CAM CO: Co is_suspicious = False')

# Bai 2
print('\n')
list_students = [
    {'id': 'SV01', 'name': '  Nguyen Van An', 'email': 'an.nguyen@rikkei.edu.vn', 'phone_number': '0987654321'},
    {'id': 'SV02', 'name': 'Tran Thi Bich  ', 'email': 'bich_gmail.com', 'phone_number': '0912345678'},
    {'id': 'SV03', 'name': 'Le Hoang Cuong ', 'email': 'cuong@gmail.com ', 'phone_number': '09876abcde'},
    {'id': 'SV04', 'name': 'Pham Minh Dung', 'email': 'dung@gmail.com ', 'phone_number': '0355667788'}
]
def validate_student_info(email, phone):
    clean_email = email.strip().lower()
    clean_phone = phone.strip()
    is_email_valid = ("@" in clean_email) and (clean_email.count("@") == 1) and (clean_email.endswith(".com") or clean_email.endswith(".edu.vn"))
    is_phone_valid = (len(clean_phone) == 10) and clean_phone.startswith("0") and clean_phone.isdigit()
    return is_email_valid, is_phone_valid

for student in list_students:
    email, phone = validate_student_info(student['email'], student['phone_number'])
    if not email:
        print(f'[{student["id"]}] {student["name"].strip()} | Email: {student["email"]} | SDT: {student["phone_number"]} -> KHONG HOP LE (Thieu @)')
    elif not phone: 
        print(f'[{student["id"]}] {student["name"].strip()} | Email: {student["email"]} | SDT: {student["phone_number"]} -> KHONG HOP LE (SDT chua chu)')
    else:
        print(f'[{student["id"]}] {student["name"].strip()} | Email: {student["email"]} | SDT: {student["phone_number"]} -> HO SO HOP LE')