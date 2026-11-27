from src.vector_db.func_vectordic import func_vectordic
import pickle #转换到二进制里面去了,保存更加方便
from pathlib import Path
from sentence_transformers import SentenceTransformer
from src.vector_db.func_get_locations import func_get_locations

def func_write_in(locations:list[str],embeddingmodel,mode) ->None :
    """执行写入操作,这里多加了一个mode以区分不同的处理方式"""
    # if not locations:
    #     raise FileNotFoundError("There is no file in this location, so I can't make the vector_db.")
    Path("data_vector").mkdir(parents=True,exist_ok=True) #便于创建多级文件；不必在文件是否存在
    if mode == "text":
        info_dict = func_vectordic(locations=locations,embeddingmodel=embeddingmodel,mode = mode)
        with open("data_vector/vector_db_text.pkl","wb") as f:
            pickle.dump(info_dict,f)
    elif mode == "graph":
        info_dict = func_vectordic(locations=locations,embeddingmodel=embeddingmodel,mode = mode)
        with open("data_vector/vector_db_pic.pkl","wb") as f:
            pickle.dump(info_dict,f)

if __name__ == "__main__":
    locations = func_get_locations("data")
    func_write_in(locations=locations,
                  embeddingmodel=SentenceTransformer('BAAI/bge-m3',revision='main',local_files_only=True),
                  mode = "text")
