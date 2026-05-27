total_bill = int(input("Nhập tổng số tiền ban đầu: "))

sale_price = 0

if total_bill >= 500000:
    sale_price = total_bill * 10 / 100
    print("Số tiền được giảm giá:", sale_price)
    print("Số tiền sau khi giảm:", total_bill - sale_price)

else:
    print("Không được giảm giá")
    print("Số tiền không được giảm giá:", sale_price)