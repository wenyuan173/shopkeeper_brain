'''
    导入流程的pdf转md：
'''

from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.state import ImportGraphState


class PdfToMdNode(BaseNode):
    ''' PDF转换md节点 '''

    name: str = "pdf_to_md_node"
    
    def process(self, state:ImportGraphState) -> ImportGraphState| dict :
        # 增量返回就用|dict，全量返回就不加
        ''' 入口节点处理流程 '''
        # 父亲节点调用该方法前，已经有异常处理+log配置
        return state
        # 增量返回{}