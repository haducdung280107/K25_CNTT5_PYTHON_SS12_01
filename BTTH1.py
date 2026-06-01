cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]
while True:
    print("---SHOPEE CART MANAGEMENT SYSTEM---")
    print("1.Xem chi tiết giỏ hàng & tính tổng tiền")
    print("2.Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3.Cập nhật số lượng của một sản phẩm")
    print("4.Xoá sản phẩm khỏi giỏ hàng")
    print("5.Thoát chương trình")
    choise=input("mời bạn nhập chức năng(1-5): ")
    if not choise.isdigit():
        print("lựa chọn không hợp lệ: ")
        continue
    choise=int(choise)
    if choise < 1 or choise > 5:
        print("lựa chọn không hợp lệ: ")
        continue
    if choise==1:
        print("---CHI TIẾT GIỎ HÀNG---")
        print("STT| Mã SP|   Tên Sản Phẩm    |SL| Đơn Giá  | Thành Tiền")
        total_quanlity=0
        total_money=0
        stt=1
        for item in cart_items:
            cart_id=item["id"]
            cart_name=item["name"]
            cart_number=item["number"]
            cart_price=item["price"]

            total_amount=cart_number * cart_price

            total_quanlity+=cart_number
            total_money+=total_amount

            print(f"{stt} | {cart_id} | {cart_name} | {cart_number} | {cart_price} | {total_amount}")
        print(f"Tổng số lượng sản phẩm trong giỏ : {total_quanlity}")
        print(f"Tổng tiền thanh toán : {total_money}")
    elif choise==2:
        new_id_cart=input("mời nhập mã sản phẩm: ").upper().strip()
        flag=1
        for item in cart_items:
            if new_id_cart==item["id"]:
                print("sản phẩm đã tồn tại")
                add_quantity=int(input("mời nhập số lượng muốn thêm : "))
                item["number"]+=add_quantity
                flag=0
                break
        if flag==1:
            print("sản phẩm chưa có ! tiến hàng thêm mới ")
            new_name_cart=input("mời nhập tên sản phẩm: ")
            while True:
                try:
                    new_quantity_cart=int(input("mời nhập số lượng sản phẩm: "))
                    if new_quantity_cart<=0:
                            print("số lượng nhập không hợp lệ !!!")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập số nguyên hợp lệ ")
            while True:
                try:
                    new_price_cart=int(input("mời nhập giá sản phẩm: "))
                    if new_price_cart<=0:
                        print("giá sản phẩm không hợp lệ !!!")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập số nguyên hợp lệ ")
            new_cart_items={
                "id":new_id_cart,
                "name":new_name_cart,
                "number":new_quantity_cart,
                "price":new_price_cart
            }
            cart_items.append(new_cart_items)
    elif choise==3:
        update_quantiy_cart=input("mời nhập mã sản phẩm cần cập nhật: ").strip().upper()
        flag=1
        for item in cart_items:
            if update_quantiy_cart==item["id"]:
                print("sản phẩm có tồn tại ")
                add_update_quantity=int(input("mời nhập số lượng muốn cập nhật: "))
                item["number"]=add_update_quantity
                flag=0
                break
        if flag==1:
            print("Không tìm thấy sản phẩm cần cập nhật")
    elif choise==4:
        delete_id_cart=input("mời nhập mã sản phẩm cần xoá: ").strip().upper()
        flag=1
        for item in cart_items:
            if delete_id_cart==item["id"]:
                cart_items.remove(item)
                flag=0
                break
        if flag==1:
            print("Không tìm thấy sản phẩm cần xoá")
    elif choise==5:
        print("thoát chương trình")
        break