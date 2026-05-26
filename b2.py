# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")
express_orders[1] = "GE102-UPDATED"
express_orders.pop(3)
current_order = express_orders.pop()

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

# (1)Phân tích lỗi
# Sau khi chạy dòng lệnh express_orders.insert(0, "GE100-FAST") thì danh sách sẽ chèn phần tử "GE100-FAST" vào vị trí đầu danh sách,các phần tử ban đâu sẽ bị đẩy lùi ra sau
# Dòng express_orders[1] = "GE102-UPDATED" sửa nhầm do đã insert thêm phần tử mới trước đó nên vị trí các phần tử ban đầu bị lùi đi 1 đơn vị nên vị trí 1 là vị trí 0 ban đầu
# Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index 2
# Dòng current_order = express_orders.pop(3) không xóa đúng do là vì vị trí của đơn hàng này đã thay đổi sau khi chèn thêm phần tử mới.
# dùng remove() để xóa đúng đơn "GE103-CANCEL":express_orders.remove("GE103-CANCEL")
# Phương thức pop() không truyền index lấy phần tử ở cuối danh sách
# Dòng current_order = express_orders.pop() lấy sai đơn hàng đang giao vì pop() không truyền chỉ số lại lấy phần tử cuối cùng (đơn hàng mới thêm vào cuối)


# (2) Sửa code
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
