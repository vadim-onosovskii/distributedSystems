import xmlrpc.client

proxy = xmlrpc.client.ServerProxy("http://localhost:8000/", allow_none=True)

print(proxy.CreateOrder())
print(proxy.GetOrderStatus(1))
print(proxy.UpdateOrderStatus(1, "out for delivery"))
print(proxy.GetOrderStatus(1))
print(proxy.ProcessPayment(1))