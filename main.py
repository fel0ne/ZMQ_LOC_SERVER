import zmq
ctx = zmq.Context()
frontend = ctx.socket(zmq.PULL)
frontend.bind("tcp://*:5555") # Сюда стучится телефон
backend = ctx.socket(zmq.PUSH)
backend.bind("tcp://*:5556")  # Отсюда забирает Аврора
print("ZMQ Broker is running...")
zmq.proxy(frontend, backend)