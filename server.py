from xmlrpc.server import SimpleXMLRPCServer

orders = {
    1: {"status": "preparing", "paid": False}
}
def create_order():
    new_id = 1
    if len(orders) > 0:
        new_id = max(orders) + 1
    orders[new_id] = {"status": "created", "paid": False}
    return "Order created"
def get_order_status(order_id):
    if order_id in orders:
        return orders[order_id]["status"]
    else:
        return "Order not found"
def update_order_status(order_id, status):
    if order_id in orders:
        orders[order_id]["status"] = status
        return "Order status updated to"
    else:
        return "Order not found"
def process_payment(order_id):
    if order_id in orders:
        orders[order_id]["paid"] = True
        return f"Payment for order {order_id} processed"
    return "Order not found"
def main():
    server = SimpleXMLRPCServer(("localhost", 8000), allow_none=True)

    server.register_function(create_order, "CreateOrder")
    server.register_function(get_order_status, "GetOrderStatus")
    server.register_function(update_order_status, "UpdateOrderStatus")
    server.register_function(process_payment, "ProcessPayment")
    server.serve_forever()


if __name__ == "__main__":
    main()
