'''
    导入流程的入口节点：
        判断上传文件是pdf/md
'''
import json
from pathlib import Path
from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.exceptions import ValidationError
from knowledge.processor.import_process.state import ImportGraphState

'''
    知识点1：子进程调用subprocess、

    知识点2：path类，面向对象路径管理库

'''
class EntryNode(BaseNode):
    ''' 入口节点 '''
    name: str = "entry_node"
    
    def process(self, state:ImportGraphState) -> ImportGraphState| dict :
        # 增量返回就用|dict，全量返回就不加
        ''' 入口节点处理流程 '''
        import_file_path = state.get("import_file_path")
        file_dir = state.get('file_dir')

        # 分支1：路径是否可用，否
        if not import_file_path or not file_dir:
            raise ValidationError("数据校验失败",self.name)

        import_file_path_obj = Path(import_file_path)

        # 分支2：2.1 md文档，2.2 pdf文档
        suffix = import_file_path_obj.suffix.lower()
        if suffix == ".pdf":
            state['is_pdf_read_enabled']=True
            state['pdf_path'] = import_file_path
        elif suffix==".md":
            state['is_md_read_enabled']
            state['md_path']=import_file_path
        else:
            raise ValidationError("文件格式暂不支持",self.name)

        file_title = import_file_path_obj.stem
        state['file_title']= file_title

        return state


# 测试
if __name__=="__main__":
    input_state = {
        "import_file_path":r"D:\ai_models\doc\万用表RS-12的使用.pdf",  # 导入文件路径
        "file_dir":r"D:\ai_models\temp_dir"    # 导入出文件目录
    }
    entry = EntryNode()
    node_state = entry.process(input_state)
    print(json.dumps(node_state,ensure_ascii = False,indent =4))