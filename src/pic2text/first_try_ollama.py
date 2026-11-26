from ollama import chat
from pathlib import Path
import base64

path = "pic/cow.png"
img = Path(path).read_bytes()
img_base64 = base64.b64encode(img).decode("utf-8")
path_2 = "pic/horse.png"
img_2 =Path(path_2).read_bytes() ##以字节的形式读取，bytes
img_base64_2 = base64.b64encode(img_2).decode("utf-8")  #先对16进制的数据进行读取，然后转成64进制，最后解码成为utf-8
response = chat(
    model="qwen2.5vl:3b",
    messages=[
        {
        'role':'user',
        'content':'Describe the image in details.',
        'images':[img_base64,img_base64_2],  #记得加上[]，表示针对列表
        }
    ],
)

print(response.message.content)
