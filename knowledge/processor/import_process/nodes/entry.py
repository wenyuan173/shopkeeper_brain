'''
    导入流程的入口节点：
        判断上传文件是pdf/md
'''

from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.state import ImportGraphState


class EntryNode(BaseNode):
    ''' 入口节点 '''

    name: str = "entry_node"
    
    def process(self, state:ImportGraphState) -> ImportGraphState| dict :
        # 增量返回就用|dict，全量返回就不加
        ''' 入口节点处理流程 '''
        # 父亲节点调用该方法前，已经有异常处理+log配置
        return state