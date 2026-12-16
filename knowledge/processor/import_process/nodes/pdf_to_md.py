'''
    导入流程的pdf转md：
'''
import json
from pathlib import Path
import subprocess
from typing import Tuple

from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.exceptions import FileProcessingError, PdfConversionError, ValidationError
from knowledge.processor.import_process.state import ImportGraphState

class PdfToMdNode(BaseNode):
    ''' PDF转换md节点 '''

    name: str = "pdf_to_md_node"
    
    def process(self, state:ImportGraphState) -> ImportGraphState| dict :
        # 增量返回就用|dict，全量返回就不加
        ''' 入口节点处理流程 '''

        # 1.数据校验，否则抛异常
        import_file_path_obj, file_dir_obj = self._validate_state_inputs_path(state)

        # 2.执行mineru转换
        code = self._execute_mineru(import_file_path_obj,file_dir_obj)
        if code != 0:
            raise PdfConversionError("pdf转换md失败",self.name)

        # 3.获取md路径，否则抛异常
        md_path_obj = self._get_md_path(import_file_path_obj, file_dir_obj)

        # 4.更新state
        state['md_path']=str(md_path_obj)

        # 5.返回
        return state

    def _validate_state_inputs_path(self,state) ->Tuple[Path,Path]:
        import_file_path = state.get("import_file_path","")
        file_dir = state.get("file_dir","")

        if not import_file_path:
            raise ValidationError("import_file_path参数不存在",self.name)

        import_file_path_obj = Path(import_file_path)
        if not import_file_path_obj.exists():
            raise FileProcessingError("PDF文件不存在",self.name)

        file_dir = state.get("file_dir","")
        if not file_dir:
            file_dir = import_file_path_obj.parent #降级处理

        file_dir_obj = Path(file_dir)
        return import_file_path_obj,file_dir_obj

    def _execute_mineru(self, import_file_path_obj,file_dir_obj) ->int:
        # 直接在子进程解析，进度和错误信息都能从 stdout 读取。
        md_path_obj = self._get_md_path(import_file_path_obj, file_dir_obj)
        # 创建父级目录
        md_path_obj.parent.mkdir(parents=True, exist_ok=True)
        proc = subprocess.Popen(
            args=["mineru-kit", "parse", str(import_file_path_obj), "--tier", "basic", "-v", "-o", str(md_path_obj)],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1
            )

        for line in proc.stdout:
            print(line.rstrip())

        return_code = proc.wait()
        return return_code

    def _get_md_path(self,import_file_path_obj,file_dir_obj):
        return file_dir_obj / import_file_path_obj.stem / "auto" /(import_file_path_obj.stem+ ".md")

    

# 测试
if __name__=="__main__":
    input_state = {
        "import_file_path":r"D:\ai_models\doc\万用表RS-12的使用.pdf",  # 导入文件路径
        "file_dir":r"D:\ai_models\temp_dir"    # 导入出文件目录
    }
    current_node = PdfToMdNode()

    node_state = current_node.process(input_state)# 自动调用父类call
    
    print(json.dumps(node_state,ensure_ascii = False,indent =4))