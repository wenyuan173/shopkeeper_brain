'''导入流程的文档切分节点。'''

# 知识点1：文档切分原理
# 知识点2：md正则表达式解析标题结构
# 

from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.state import ImportGraphState


class DocumentSplitNode(BaseNode):
    '''文档切分节点。'''

    name: str = "document_split_node"

    def process(self, state: ImportGraphState) -> ImportGraphState | dict:
        '''处理文档切分，当前原样返回完整状态。'''
        # 父类统一处理日志和异常，增量更新时只返回发生变化的字段。
        return state
