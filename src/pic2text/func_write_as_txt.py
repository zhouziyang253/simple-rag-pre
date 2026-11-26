import pickle
from pathlib import Path
from src.pic2text.func_pic2text import func_pic2text
from src.vector_db.func_get_locations import func_get_locations

def func_write_as_text(p2t_model,pic_locations:list[str]) ->None:
    """将图片转化为文字内容存起来，存放在data_pic2text，每张图片一个txt"""
    texts = func_pic2text(p2t_model=p2t_model,pic_locations=pic_locations)
    Path("data_pic2text").mkdir(parents=True,exist_ok=True) #便于创建多级文件；不必在文件是否存在
    for i,text in enumerate(texts):
        with open(f"data_pic2text/pic2text{i}.txt","w+") as f:
            f.write(text)
    

if __name__=="__main__":
    func_write_as_text(p2t_model="qwen2.5vl:3b",pic_locations=func_get_locations("pic"))