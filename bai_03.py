
invoice_count = int(input("Nhập tổng số lượng hóa đơn trong ca: "))

first_invoice = float(input("Nhập giá trị hóa đơn thứ 1: "))

max_invoice = first_invoice
min_invoice = first_invoice


for i in range(2, invoice_count + 1):
    invoice_value = float(input(f"Nhập giá trị hóa đơn thứ {i}: "))

  
    if invoice_value > max_invoice:
        max_invoice = invoice_value


    if invoice_value < min_invoice:
        min_invoice = invoice_value

print("\n===== KẾT QUẢ THỐNG KÊ =====")
print(f"Hóa đơn lớn nhất (Max): {max_invoice:,} VND")
print(f"Hóa đơn nhỏ nhất (Min): {min_invoice:,} VND")