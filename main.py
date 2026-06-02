express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append ("GE104")
express_orders.insert (0, "GE100-FAST")
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)
express_orders[-2] = "GE102-UPDATED"

print(f"Danh sách đơn hàng còn lại: {express_orders}")
print(f"Đơn hàng đang giao: {current_order}")

# Sau khi chạy dòng lệnh express_orders.insert(0, "GE100-FAST"), danh sách express_orders thay đổi 
# tất cả các phần tử bị đẩy lùi về sau để chèn GE100-FAST vào đầu
# Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG" vì sau khi insert phần tử GE101
# nằm ở index 1 thay vì GE102-WRONG, 