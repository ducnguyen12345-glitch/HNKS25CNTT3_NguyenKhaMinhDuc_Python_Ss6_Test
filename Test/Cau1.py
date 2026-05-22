price = int(input('Nhập đơn giá sản phẩm: '))
quantity = int(input('Nhập số lượng cần mua: '))

total = price * quantity

if total >= 1000000:
    total = total * 0.9
    print(f'Đơn hàng được giảm giá 10%: {total} VND')
else:
    total = total
    print(f'Đơn không được giảm giá: {total} VND')



