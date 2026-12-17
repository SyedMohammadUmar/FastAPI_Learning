import os
from dotenv import load_dotenv

# for manual key injection
# key= os.getenv("MY_KEY")
# print(key)

load_dotenv()           # this line loads the env file


key=os.getenv("MY_KEY")
if key is None:
    raise RuntimeError("MY_KEY is not set")
print(key)