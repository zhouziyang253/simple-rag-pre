import pickle
from pathlib import Path

from src.pic2text.func_pic2text import func_pic2text
from src.vector_db.func_get_locations import func_get_locations
pic_locations = func_get_locations("pic")
texts = func_pic2text(p2t_model="qwen2.5vl:3b",pic_locations=pic_locations)
Path("data_pic2text").mkdir(parents=True,exist_ok=True) #便于创建多级文件；不必在文件是否存在
for i,text in enumerate(texts):
    with open(f"data_pic2text/pic2text{i}.txt","w+") as f:
        f.write(text)
