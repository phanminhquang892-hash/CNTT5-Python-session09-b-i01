"""
1. insert(0, "GE000")
- Chèn "GE000" vào đầu danh sách.
- Các phần tử phía sau bị dịch sang phải.

2. delivery_orders[1] = "GE002-UPDATED"
- Sai vị trí.
- Sau khi insert(), "GE002" nằm ở index 2.

3. remove(3)
- remove() xóa theo giá trị.
- Trong danh sách không có giá trị 3 nên báo lỗi.

4. pop()
- pop() lấy phần tử cuối cùng ra khỏi danh sách.
- Cần lưu vào biến transferred_order.
"""

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)