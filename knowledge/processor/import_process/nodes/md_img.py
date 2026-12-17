'''
    导入流程md转img：

    知识点1：VLM生成图片摘要
    知识点2：正则表达式
    知识点3：MinIO对象存储
    知识点4：API调用的速率控制


'''

from knowledge.processor.import_process.base import BaseNode
from knowledge.processor.import_process.state import ImportGraphState


class MdToImgNode(BaseNode):
    ''' PDF转换md节点 '''

    name: str = "md_to_img_node"
    
    def process(self, state:ImportGraphState) -> ImportGraphState| dict :
        # 增量返回就用|dict，全量返回就不加
        ''' 入口节点处理流程 '''
        # 父亲节点调用该方法前，已经有异常处理+log配置
        return state
        # 增量返回{}