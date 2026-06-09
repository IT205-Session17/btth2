# Phân Tích Và Thiết Kế Giải Pháp
# 1. Cơ chế hoạt động của tham số key trong hàm sort() và cơ chế Tuple (-rating, price)
# Tham số key trong sort(): Khi cậu truyền một hàm (hoặc hàm ẩn danh lambda) vào tham số key, Python sẽ không sắp xếp các chuỗi sản phẩm một cách mù quáng. Thay vào đó, nó sẽ chạy hàm đó lên từng phần tử để trích xuất ra một "giá trị đại diện" (gọi là khóa định giá), rồi dựa vào khóa đó để tiến hành so sánh và sắp xếp mảng gốc.
# Cơ chế Tuple đa tiêu chí (-rating, price): Khi Python so sánh hai Tuple với nhau, nó sẽ so sánh phần tử đầu tiên trước (vị trí index 0). Nếu phần tử đầu tiên bằng nhau, nó mới nhảy sang phần tử thứ hai (vị trí index 1).
# Mặc định, hàm sort() của Python luôn sắp xếp theo thứ tự tăng dần (từ nhỏ đến lớn).
# Khi ta đổi dấu Rating thành âm (-rating), sản phẩm nào có Rating càng cao (ví dụ: 4.8) sẽ biến thành số âm càng nhỏ (-4.8). Trong toán học, -4.8 nhỏ hơn -4.5, do đó Python sẽ đẩy -4.8 lên trước. Kết quả là ta đạt được logic Rating giảm dần.
# Đối với tiêu chí thứ hai, price giữ nguyên dấu dương, vì vậy nó vẫn tuân theo quy tắc mặc định là Giá tăng dần.
# 2. Cơ chế cộng dồn Accumulator của hàm reduce()
# Hàm functools.reduce(function, sequence) hoạt động theo cơ chế cuộn chiếu (rolling/folding) luỹ tiến qua từng phần tử của danh sách:
# Nó sử dụng một biến trung gian gọi là Accumulator (biến tích lũy/cộng dồn) để lưu trữ kết quả của các bước trước đó.
# Đầu tiên, reduce bốc 2 phần tử đầu tiên trong danh sách ra, ném vào hàm lambda acc, current: acc + current. Kết quả tính được sẽ được nạp vào biến acc.
# Ở các bước tiếp theo, reduce lấy giá trị acc hiện tại cộng tiếp với phần tử kế cận (current) cho đến khi duyệt qua toàn bộ danh sách, thu về một giá trị duy nhất là tổng toàn bộ mảng.

import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000"
]

def display_labels(products):
    """Hiển thị tem nhãn sản phẩm sử dụng format_map và F-String padding."""
    print("DANH SÁCH TEM NHÃN")
    if not products:
        print("Hệ thống chưa có dữ liệu sản phẩm.")
        return

    for item in products:
        parts = item.split('-')
        
        if len(parts) < 4:
            pid = parts[0] if len(parts) > 0 else "Không rõ"
            print(f"Bỏ qua sản phẩm [{pid}] do sai cấu trúc dữ liệu")
            continue
            
        if not parts[2].isdigit():
            print(f"Bỏ qua sản phẩm [{parts[0]}] do giá tiền lỗi định dạng")
            continue

        formatted_id = f"{parts[0]:<10}"
        formatted_price = f"{int(parts[2]):,}"
        
        prod_data = {
            "id": formatted_id,
            "name": parts[1],
            "price": formatted_price,
            "rating": parts[3]
        }
        
        template = "Mã: {id} | Tên: {name:<22} | Giá: {price} VND | Rating: {rating}*"
        print(template.format_map(prod_data))

def get_sort_key(item):
    """Hàm trích xuất khóa phục vụ sắp xếp đa tiêu chí (-rating, price)."""
    parts = item.split('-')
    rating_str = parts[3]
    if rating_str.replace('.', '', 1).isdigit():
        rating = float(rating_str)
    else:
        rating = 0.0
    price = int(parts[2])
    return (-rating, price)
def sort_products(products):
    """Sắp xếp sản phẩm theo Rating giảm dần và Giá tăng dần."""
    print("SẮP XẾP SẢN PHẨM")
    if not products:
        print("Hệ thống chưa có dữ liệu sản phẩm.")
        return

    valid_products = []
    for item in products:
        parts = item.split('-')
        if len(parts) < 4:
            pid = parts[0] if len(parts) > 0 else "Không rõ"
            print(f"Bỏ qua sản phẩm [{pid}] do sai cấu trúc dữ liệu")
            continue
        if not parts[2].isdigit():
            print(f"Bỏ qua sản phẩm [{parts[0]}] do giá tiền lỗi định dạng")
            continue
        valid_products.append(item)

    valid_products.sort(key=get_sort_key)
    
    products.clear()
    for item in valid_products:
        products.append(item)
        
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for idx, item in enumerate(products, start=1):
        print(f"{idx}. {item}")

def calculate_total_value(products):
    """Tính tổng giá trị kho hàng bằng List Comprehension và functools.reduce."""
    print("TỔNG GIÁ TRỊ KHO")
    if not products:
        print("Tổng giá trị các mặt hàng hiện tại là: 0 VND.")
        return 0

    prices = [
        int(item.split('-')[2]) 
        for item in products 
        if len(item.split('-')) == 4 and item.split('-')[2].isdigit()
    ]
    
    if not prices:
        print("Tổng giá trị các mặt hàng hiện tại là: 0 VND.")
        return 0
        
    total = functools.reduce(lambda acc, current: acc + current, prices)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")
    return total

def display_menu():
    print("E-COMMERCE ANALYTICS")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (reduce)")
    print("4. Đóng hệ thống")

def main():
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case "1":
                display_labels(product_list)
            case "2":
                sort_products(product_list)
            case "3":
                calculate_total_value(product_list)
            case "4":
                print("Hệ thống đã đóng. Cảm ơn bạn đã sử dụng dịch vụ!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn số từ 1-4!")

main()