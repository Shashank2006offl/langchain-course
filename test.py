from langserve import RemoteRunnable

chain = RemoteRunnable("http://localhost:8002/chain/c/N4XyA")
res =chain.invoke({ "language": "French", "text": "Hello, how are you?" })
print(res)