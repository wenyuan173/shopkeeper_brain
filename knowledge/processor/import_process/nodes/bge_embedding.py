'''导入流程的BGE 向量化节点。'''

from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.state import ImportGraphState


class BgeEmbeddingNode(BaseNode):
    '''BGE 向量化节点。'''

    name: str = "bge_embedding_node"

    def process(self, state: ImportGraphState) -> ImportGraphState | dict:
        '''处理BGE 向量化，当前原样返回完整状态。'''
        # 父类统一处理日志和异常，增量更新时只返回发生变化的字段。
        return state
