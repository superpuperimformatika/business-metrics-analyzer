
from pytm import TM, Actor, Server, Datastore, Dataflow, Boundary

# Создание модели угроз
tm = TM("Модель угроз: оформление заказа в интернет-магазине")
tm.description = "Архитектура процесса оформления и оплаты заказа"

# Границы доверия
internet = Boundary("Интернет")
dmz = Boundary("DMZ")
internal_net = Boundary("Внутренняя сеть")
external_payment = Boundary("Внешний платёжный шлюз")

# 1. Клиент
customer = Actor("Клиент (браузер)")
customer.inBoundary = internet

# 2. Веб-приложение
web_app = Server("Веб-приложение (Frontend)")
web_app.inBoundary = dmz
web_app.OS = "Linux"
web_app.isHardened = False

# 3. API-шлюз
api_gateway = Server("API-шлюз")
api_gateway.inBoundary = internal_net

# 4. Сервис заказов
order_service = Server("Сервис заказов")
order_service.inBoundary = internal_net

# 5. Платёжный шлюз
payment_gateway = Server("Платёжный шлюз")
payment_gateway.inBoundary = external_payment

# 6. База данных заказов
order_db = Datastore("База данных заказов")
order_db.inBoundary = internal_net
order_db.isEncrypted = False
order_db.storesSensitiveData = True

# 7. Хранилище сессий
session_store = Datastore("Хранилище сессий (Redis)")
session_store.inBoundary = internal_net

# Потоки данных
Dataflow(
    customer, web_app,
    "Поиск товаров и оформление заказа",
    protocol="HTTPS"
)

Dataflow(
    web_app, api_gateway,
    "Вызов бизнес-логики",
    protocol="REST/HTTPS"
)

Dataflow(
    api_gateway, order_service,
    "Создание заказа",
    protocol="gRPC"
)

Dataflow(
    order_service, order_db,
    "Запись и чтение заказа",
    protocol="SQL"
)

Dataflow(
    order_service, payment_gateway,
    "Инициирование платежа",
    protocol="HTTPS"
)

Dataflow(
    web_app, session_store,
    "Проверка сессии",
    protocol="Redis"
)

# Запуск моделирования угроз
if __name__ == "__main__":
    tm.process()
