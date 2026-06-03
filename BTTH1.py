# (1): phân tích và thiết kế giải pháp
# Input: người dùng nhập lựa chọn menu (kiểu str), nhập mã sản phẩm (str), tên sản phẩm (str), số lượng (int), đơn giá (int)
# Output: in ra chi tiết giỏ hàng, thêm/cập nhật/xóa sản phẩm, tính tổng tiền, hoặc thoát chương trình
#
# Giải pháp:
# - Dùng vòng lặp while True để hiển thị menu chính cho đến khi chọn thoát
# - Dùng list để lưu giỏ hàng, mỗi phần tử là một list con gồm:
#   [Mã SP, Tên SP, Số lượng, Đơn giá, Thành tiền]
# - Chức năng 1: xem chi tiết giỏ hàng & tính tổng tiền
#   + Duyệt list bằng enumerate() để in ra chi tiết từng sản phẩm
#   + Tính tổng tiền bằng cách cộng dồn thành tiền của từng sản phẩm
# - Chức năng 2: thêm sản phẩm mới / cộng dồn số lượng
#   + Nhập thông tin sản phẩm
#   + Nếu mã sản phẩm đã tồn tại thì cộng dồn số lượng và cập nhật thành tiền
#   + Nếu chưa tồn tại thì append() thêm mới vào list
# - Chức năng 3: cập nhật số lượng của giỏ hàng
#   + Nhập mã sản phẩm cần cập nhật
#   + Nếu tồn tại thì gán lại số lượng mới và cập nhật thành tiền
#   + Nếu không tồn tại thì báo lỗi
# - Chức năng 4: xóa sản phẩm khỏi giỏ hàng
#   + Nhập mã sản phẩm cần xóa
#   + Nếu tồn tại thì pop() theo index
#   + Nếu không tồn tại thì báo lỗi
# - Chức năng 5: thoát chương trình
#   + In thông báo và break vòng lặp
# - Edge case:
#   + Nếu giỏ hàng rỗng thì báo "Hiện tại không có sản phẩm nào"
#   + Nếu nhập sai lựa chọn menu thì báo "Chức năng không hợp lệ"
#   + Nếu nhập sai kiểu dữ liệu (ví dụ số lượng không phải số) thì cần kiểm tra và báo lỗi
#
# Pseudocode:
# while True:
#   in menu chính
#   nhập lựa chọn
#   match choice:
#       case "1": hiển thị chi tiết giỏ hàng và tính tổng tiền
#       case "2": thêm sản phẩm mới hoặc cộng dồn số lượng
#       case "3": cập nhật số lượng sản phẩm theo mã
#       case "4": xóa sản phẩm theo mã
#       case "5": thoát chương trình
#       case _: báo lỗi



list_products = [['P001', 'Dien Thoai iPhone 15', 1, 25000000, 25000000], ['P002', 'Op Lung Silicon', 2, 150000, 300000]]
total_price = 0

while True:
    print('='*50)
    print('SHOPEE CART MANAGEMENT SYSTEM'.center(50))
    print('='*50)
    print('  1. Xem chi tiết giỏ hàng & Tính tổng tiền\n' \
    '  2. THêm sản phẩm mới / Cộng dồn số lượng\n' \
    '  3. Cập nhật số lượng của giỏ hàng\n' \
    '  4. Xóa sản phẩm khỏi giỏ hàng\n' \
    '  5. Thoát chương trình')
    print('='*50)
    choice = input('Mời bạn chọn chức năng (1-5): ')

    match choice:
        case '1':
            print()
            print("--- CHI TIẾT GIỎ HÀNG ---")
            print(f"{'STT':<3}|{'Mã SP':<8}|{'Tên Sản Phẩm':<40}|{'SL':<3}|{'Đơn Giá':<15}|{'Thành Tiền':<15}")
            print('='*90)
            for index, product in enumerate(list_products, 1):
                print(f'{index:<3}|{product[0]:<8}|{product[1]:<40}|{product[2]:<3}|{product[3]:<15}|{product[4]:<15}')
                total_price += product[4]
            print('='*90)
            print(f'Tổng số lượng sản phẩm trong giỏ: {len(list_products)}')
            print(f'TỔNG TIỀN THANH TOÁN: {total_price}')
            print()
        case '2':
            print()
            print('--- THÊM SẢN PHẨM MỚI / CỘNG DỒN SỐ LƯỢNG ---')
            new_id = input('Nhập mã sản phẩm: ').strip().upper()
            new_product = input('Nhập tên sản phẩm: ').strip()
            new_quantity = int(input('Nhập số lượng: ').strip())
            new_price = int(input('Nhập đơn giá: ').strip())

            found = False
            for index, product in enumerate(list_products):
                if(product[0] == new_id):
                    print('Mã sản phẩm đã tồn tại! Tiến hành cập nhật...')
                    product[2] += new_quantity
                    product[4] = product[3] * product[2]
                    print('Chọn chức năng 1 để kiểm tra...')
                    found = True
                    break
            if (found == False):
                print('Mã sản phẩm không tồn tại! Tiến hành thêm mới!!')
                list_products.append([new_id, new_product, new_quantity, new_price])
            print()
                     
        case '3':
            if (list_products == []):
                print('Hiện tại không có sản phẩm nào!!')
                print()
                continue
            print()
            print('--- CẬP NHẬT SỐ LƯỢNG CỦA MỘT SẢN PHẨM ---')
            search_id = input('Nhập id sản phẩm muốn cập nhật số lượng: ').strip().upper()
            found = False
            for index, product in enumerate(list_products):
                if (product[0] == search_id):
                    new_quantity = int(input('Đã tìm thấy sản phẩm! Nhập số lượng muốn cập nhật: ').strip())
                    product[2] = new_quantity
                    product[4] = product[3] * product[2]
                    found = True
                    print('Chọn chức năng 1 để kiểm tra...')
                    break
            if (found == False):
                print('Mã sản phẩm bạn nhập không tồn tại!!')
                print()
            print()
        case '4':
            if (list_products == []):
                print('Hiện tại không có sản phẩm nào!!')
                print()
                continue
            print()
            print('--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---')
            search_id = input('Nhập id sản phẩm muốn xóa: ').strip().upper()
            found = False
            for index, product in enumerate(list_products):
                if (product[0] == search_id):
                    confirm = input('Đã tìm thấy sản phẩm!\n' \
                    'nhập 1 để xác nhận xóa\n' \
                    'nhập 2 để hủy\n' \
                    '> nhập xác nhận: ').strip()
                    found = True
                    if (confirm == '1'):
                        list_products.pop(index)
                        print('Xóa thành công!\n' \
                        'Nhập chức năng 1 để kiểm tra...')
                    elif (confirm == '0'):
                        print('Hoàn thành với thao tác không xóa...')
                        break
            if (found == False):
                print('Mã sản phẩm bạn nhập không tồn tại!!')
                print()

            print()
        case '5':
            print('Thoát chương trình!')
            break
        case _:
            print('Chức bạn chọn không hợp lệ!!')