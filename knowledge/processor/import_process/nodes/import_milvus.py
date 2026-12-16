'''导入流程的Milvus 数据导入节点。'''

from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.state import ImportGraphState


class ImportMilvusNode(BaseNode):
    '''Milvus 数据导入节点。'''

    name: str = "import_milvus_node"

    def process(self, state: ImportGraphState) -> ImportGraphState | dict:
        '''处理Milvus 数据导入，当前原样返回完整状态。'''
        # 父类统一处理日志和异常，增量更新时只返回发生变化的字段。
        return state
