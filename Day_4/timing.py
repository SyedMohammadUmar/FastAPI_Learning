import sys
import time
import threading
import httpx

url = "http://127.0.0.1:8000"+sys.argv[1]
start= time.time()

def call(n):
    r= httpx.get(url,timeout=30)
    print(f"request {n} finished at {time.time() - start:.1f}s: {r.status_code} {r.text}")
threads= [threading.Thread(target=call,args=(i,)) for i in (1,2)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print(f"total : {time.time()-start:.1f}s")
