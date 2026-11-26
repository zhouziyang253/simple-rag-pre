from ollama import chat
from pathlib import Path
import base64
from src.vector_db.func_get_locations import func_get_locations
from src.vector_db.fuc_write_in import func_write_in
from sentence_transformers import SentenceTransformer
def func_pic2text(p2t_model:str,pic_locations:list[str]):
    texts = [] #这是一个将要转换到json的列表
    for i,location in enumerate(pic_locations):
        img_16 = Path(location).read_bytes() #以字节的形式读取，bytes
        img_base64 = base64.b64encode(img_16).decode('utf-8') #先对16进制的数据进行读取，然后转成64进制，最后解码成为utf-8

        response = chat(
            model=p2t_model,
            messages=[
                {
                'role':'user',
                'content':'Describe the image in details. ',
                'images':[img_base64],  #记得加上[]，表示针对列表
                }
            ],
        )
        pic2text = f"The {i} of the picture--\nLocation:{location}\nContent:{response.message.content}\n\n"
        texts.append(pic2text)
    return texts


if __name__ =="__main__":
    pic_locations = func_get_locations("pic")
    texts = func_pic2text(p2t_model="qwen2.5vl:3b",pic_locations=pic_locations)
    for text in texts:
        print(text)