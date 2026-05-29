product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                prod = product_list[i]
                
                if prod["quantity"] == 0:
                    status = "Hết hàng"
                elif prod["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                    
                print(f"{i + 1}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | Giá: {prod['price']} | Tồn kho: {prod['quantity']} | Đã bán: {prod['sold']} | Trạng thái: {status}")
                
    elif choice == "2":
        sell_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        
        found_prod = None
        for prod in product_list:
            if prod["product_id"] == sell_id:
                found_prod = prod
                break
                
        if found_prod is None:
            print("Không tìm thấy sản phẩm cần bán")
        else:
            sell_quantity_str = input("Nhập số lượng khách mua: ").strip()
            
            if sell_quantity_str.isdigit():
                sell_quantity = int(sell_quantity_str)
                
                if sell_quantity > 0:
                    if sell_quantity <= found_prod["quantity"]:
                        found_prod["quantity"] -= sell_quantity
                        found_prod["sold"] += sell_quantity
                        total_pay = sell_quantity * found_prod["price"]
                        print(f"Bán hàng thành công! Số tiền khách cần thanh toán: {total_pay}")
                    else:
                        print("Số lượng trong kho không đủ để bán")
                else:
                    print("Số lượng mua không hợp lệ")
            else:
                print("Số lượng mua không hợp lệ")
                
    elif choice == "3":
        import_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        
        found_prod = None
        for prod in product_list:
            if prod["product_id"] == import_id:
                found_prod = prod
                break
                
        if found_prod is None:
            print("Không tìm thấy sản phẩm cần Nhập kho")
        else:
            import_quantity_str = input("Nhập số lượng nhập thêm: ").strip()
            
            if import_quantity_str.isdigit():
                import_quantity = int(import_quantity_str)
                
                if import_quantity > 0:
                    found_prod["quantity"] += import_quantity
                    print("Nhập thêm hàng vào kho thành công")
                else:
                    print("Số lượng Nhập kho không hợp lệ")
            else:
                print("Số lượng Nhập kho không hợp lệ")
                
    elif choice == "4":
        total_store_revenue = 0
        has_sales = False
        
        for prod in product_list:
            if prod["sold"] > 0:
                has_sales = True
                break
                
        if not has_sales:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            
            best_seller = product_list[0]
            for i in range(len(product_list)):
                prod = product_list[i]
                prod_revenue = prod["price"] * prod["sold"]
                total_store_revenue += prod_revenue
                
                print(f"{i + 1}. {prod['product_name']} | Đã bán: {prod['sold']} | Doanh thu: {prod_revenue}")
                
                if prod["sold"] > best_seller["sold"]:
                    best_seller = prod
                    
            print(f"\nTổng doanh thu: {total_store_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller['product_name']}")
            
    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')