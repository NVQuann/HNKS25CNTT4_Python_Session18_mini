orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

LINE = "="*60
LINEWITHMUSU = "-"*60

def check_list_is_empty(products_list):
    if(len(products_list) == 0):
        return True
    return False 

def show_products(products_list):
    if(check_list_is_empty(products_list)):
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return
    print(" DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ".center(88, "="))
    print(f"| {'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':<20} | {'TRẠNG THÁI':<20} | ") 
    print("-"*88)
    for item in products_list:
        print(f"| {item['id']:<10} | {item['name']:<25} | {item['price']:<20} | {item['status']:<20} |")
    print("="*88)

def find_product_by_id(products_list, id_wanna_find):
    return next((i for i, value in enumerate(products_list) if value["id"] == id_wanna_find), -1)

def add_product(products_list):
    while True:
        id_to_add = input("Vui lòng nhập mã sản phẩm (ID): ").strip().upper()
        if(not id_to_add):
            print("Mã sản phẩm không được để trống !")
            continue 
        if(find_product_by_id(products_list, id_to_add) != -1):
            print("[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống ! (ERR-01)")
            continue 
        break 
    print("-"*60)
    print(" THÊM SẢN PHẨM MỚI !".center(60, "="))
    while True:
        product_name = input("Vui lòng nhập tên đại lý: ").strip().title()
        if(not product_name):
            print("Tên đại lý không được để trống hoặc khoảng trắng !")
            continue 
        break 
    while True:
        try:
            product_price = int(input("Nhập giá bán: "))
        except:
            print("Giá bán không phù hợp với kiểu dữ liệu !")
            continue 
        if (product_price <= 0):
            print("Giá bán phải là số lớn hơn 0 !")
            continue 
        break 
    products_list.append(
        {
            "id": id_to_add,
            "name": product_name,
            "price": product_price,
            "status": "Unpaid"
        }
    )
    print(f"[Thành công]: Đơn hàng {id_to_add} đã được tạo thành công !")
            
def update_price(products_list):
    print(" CẬP NHẬT SẢN PHẨM ".center(60, "="))
    while True:
        id_to_update = input("Vui lòng nhập mã sản phẩm (ID) cần phải sửa: ").strip().upper()
        if(not id_to_update):
            print("Mã sản phẩm không được để trống !")
            continue 
        if(find_product_by_id(products_list, id_to_update) == -1):
            print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã [{id_to_update}] ! (ERR-03)")
            continue 
        break 
    find_index = find_product_by_id(products_list, id_to_update)
    if(products_list[find_index]["status"] == "Paid"):
        print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó ! (ERR-04)")
        return 
    print("-"*60)
    print(f"Tìm thấy đơn hàng của: {products_list[find_index]['name']} (Giá hiện tại: {products_list[find_index]['price']})")
    products_list[find_index].update(
        {
            "status": "Paid"
        }
    )
    print(f"[Thành công]: Đơn hành {id_to_update} đã được cập nhật trạng thái là đã THANH TOÁN")

def exam_product(products_list:list) -> None:
    result_sum = sum(item["price"] for item in products_list if item["status"] == "Paid")
    
    extra_fee = 0.05 if (result_sum >= 100000000) else 0
    print("--- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ---")
    print(
        f"+ Tổng doanh thu thực tế (Đã thanh toán): {result_sum:,} VND \n"
        f"+ Tỉ lệ chiết khấu áp dụng: {int(extra_fee * 100)}% \n"
        f"+ Số tiền chiết khấu đại lý nhận lại: {int(extra_fee * result_sum):,} VND"
    )

def show_menu():
    return int(input(
        f"{LINEWITHMUSU} \n"
        f"{'QUẢN LÝ ĐƠN HÀNG - AGENT ORDER '.center(60, '=')}\n"
        f"{'[1]. Xem danh sách sản phẩm hiện có'.ljust(60, ' ')}\n"
        f"{'[2]. Tạo  mới một sản phẩm'.ljust(60, ' ')}\n"
        f"{'[3]. Cập nhật trạng thái thanh toán'.ljust(60, ' ')}\n"
        f"{'[4]. Tính tổng doanh thu & Chiết khấu'.ljust(60, ' ')}\n"
        f"{'[5]. Thoát chương trình'.ljust(60, ' ')}\n"
        f"{LINE} \n"
        f">>> Lựa chọn của bạn: "  
    ))

def main():
    while True:
        try:
            choose = show_menu()
        except:
            print("[! Lỗi] Lựa chọn không phù hợp kiểu dữ liệu số !")
            continue 
        match choose:
            case 1:
                print()
                show_products(orders)
                print()
            case 2:
                print()
                add_product(orders)
                print()
            case 3:
                print()
                update_price(orders)
                print()
            case 4:
                print()
                exam_product(orders)
                print()
            case 5:
                print()
                print("CẢM ƠN BẠN VÌ ĐÃ SỬ DỤNG PHẦN MỀM !\n[CHƯƠNG TRÌNH KẾT THÚC]")
                print()
                break
            case _:
                print("[! Lỗi] Chỉ được chọn từ [1 - 5]")
                
main()