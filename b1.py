# 15000 đang được gán cho discount, 0.1 đang được gán cho shipping_fee  
# Do truyền sai vị trí, công thức máy tính thực hiện 100,000 - (100,000 x 15,000) + 0.1 sau đó láy giá gốc trừ đi thì bị âm nặng 
# lỗi TypeError vì final_payment = order_total + 5000 bị sập vì Python không thể thực hiện phép cộng giữa một đối tượng kiểu NoneType (không có giá trị) và một đối tượng kiểu int (số nguyên)
# order_total đang mang giá trị None vì calculate_final_price cũ chỉ sử dụng lệnh print() để hiển thị chứ không có từ khóa return ở cuối hàm. Trong Python, một hàm không có return sẽ mặc định trả về None
# print chỉ in giá trị của biến ra màn hình Console để con người đọc, hệ thống hoàn toàn không lưu giữ lại được con số đó để tính toán tiếp
# return trả kết quả về cho nơi gọi hàm. Nó cho phép chương trình lấy kết quả đó gán vào một biến khác để đem đi cộng, trừ, nhân, chia ở các bước sau
# Cần thay thế dòng lệnh print("Đã tính xong tổng tiền:", total) bên trong hàm thành return total, đồng thời khi gọi hàm phải truyền các con số vào đúng thứ tự vị trí: (price, discount, shipping_fee).

def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)

final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)