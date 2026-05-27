#insert(0, value) chèn phần tử vào vị trí index 0 => các phần tử cũ sẽ bị đẩy sang phải
#delivery_orders[1] là "GE001" nhưng  lại sửa thành "GE002-UPDATED"

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)