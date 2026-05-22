total_product = 0
valid_container = 0

while True:
    products = int(input(f'Nhập số sản phẩm thùng: '))

    if products < 0:
        print('Số lượng không hợp lệ, bỏ qua thùng này!')
        continue
    elif products == 0:
        print('Chương trình đã kiểm đếm xong!')
        break
    else:
        total_product += products
        valid_container+=1

print(f'\nTổng số thùng hàng hợp lệ: {valid_container} thùng')
print(f'Tổng số lượng sản phẩm thu được: {total_product} sản phẩm')   