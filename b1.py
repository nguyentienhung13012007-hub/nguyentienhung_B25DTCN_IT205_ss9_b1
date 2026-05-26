# sau khi chạy thì GE000 được thêm vào đầu danh sách và các phần tử khác lùi 1 vị trí 
# sửa sai vì chạy từ trên xuống dưới thì đã được thêm GE000 nên vị trí phải là [2] thì mới cập nhật đúng
# sau khi thêm thì GE002 đang nằm ở index[2]
# dòng này gây lỗi vì 3 không tồn tại trong danh sách
# phương thức remove  xóa phần tử theo giá 
# Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh delivery_orders.remove("GE003-CANCEL")
# pop dùng để xóa theo index và trả vveef gtr của phần tử đó  ko qtam có tồn tại không chỉ xóa theo chỉ số lỗi nếu chỉ số ko có index hợp 
# chương trình báo lỗi khi in vì transferred_order không được khai báo 
# muốn lưu lại cần 1 biến ,dùng transferred_order=delivery_orders.pop(3)

# sửa code:
# Danh sach đon hang ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Them don hang moi vao cuoi danh sách
delivery_orders.append("GE004")

# Chen don hang hoa toc vao dau danh sach
delivery_orders.insert(0, "GE000")

# Sua ma don hang GE002 thanh GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xoa đon hàng bi khach hủy
delivery_orders.remove("GE003-CANCEL")

# Lay đon hang cuoi cung ra de ban giao cho tai xe khac
transferred_order=delivery_orders.pop()

print("Danh sach đon hang con lai:", delivery_orders)
print("Đon hang đuoc ban giao:", transferred_order)