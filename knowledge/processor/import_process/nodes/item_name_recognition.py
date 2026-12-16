'''导入流程的商品名称识别节点。'''

from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.state import ImportGraphState


class ItemNameRecognitionNode(BaseNode):
    '''商品名称识别节点。'''

    name: str = "item_name_rec_node"

    def process(self, state: ImportGraphState) -> ImportGraphState | dict:
        '''处理商品名称识别，当前原样返回完整状态。'''
        # 父类统一处理日志和异常，增量更新时只返回发生变化的字段。
        return state
