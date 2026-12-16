# 导入流程图——langraph框架
# 条件路由+顺序执行+结束节点
# 9步骤：1图状态——2定义节点——3图实例——4添加节点——5添加边——6编译图——7启动图——8解析图结果——打印图
from langgraph.graph import END, StateGraph
from langgraph.graph.state import CompiledStateGraph

from knowledge.processor.import_process.nodes.bge_embedding import BgeEmbeddingNode
from knowledge.processor.import_process.nodes.document_split import DocumentSplitNode
from knowledge.processor.import_process.nodes.entry import EntryNode
from knowledge.processor.import_process.nodes.import_milvus import ImportMilvusNode
from knowledge.processor.import_process.nodes.item_name_recognition import ItemNameRecognitionNode
from knowledge.processor.import_process.nodes.md_img import MdToImgNode
from knowledge.processor.import_process.nodes.pdf_to_md import PdfToMdNode
from knowledge.processor.import_process.state import ImportGraphState, create_default_state

def load_file_route(state:ImportGraphState):
    ''' 根据上传文件的分支路由 '''
    if state.get("is_pdf_read_enabled",False):
        return "pdf_to_md_node"
    elif state.get("is_md_read_enabled",False):
        return "md_img_node"
    else: #兜底程序（都不是的情况
        return END
    
    '''
    知识点1：def 函数名称(参数名称: 参数类型) -> 返回值类型（和js不一样）:
        函数体
        return 返回值
    
    知识点2：字典{A,B,C}
            赋值：state["is_pdf_read_enabled"] = True
            用.get()是直接取值   state.get("is_pdf_read_enabled")

    知识点3： 列表list []  按位置取值，可以修改
             元组tuple ()  按位置取值，不可修改
             字典dict {}  按名字取值，可以修改
    '''

def create_import_graph() ->CompiledStateGraph:

    '''
    创建图流程结构:
        entry_node
              │
              ├── (PDF) ──> pdf_to_md_node ──┐
              │                              │
              └── (MD) ─────────────────────>├──> md_img_node
                                              │
                                              v
                                      document_split_node
                                              │
                                              v
                                      item_name_rec_node
                                              │
                                              v
                                        bge_embedding_node
                                              │
                                              v
                                        import_milvus_node
                                              │
                                              v
                                             END
    '''
    # 1.定义状态————有state父类 state.py

    # 2.定义节点————在nodes文件夹
    nodes = {
        "entry_node": EntryNode(),
        "pdf_to_md_node": PdfToMdNode(),
        "md_img_node": MdToImgNode(),
        "document_split_node": DocumentSplitNode(),
        "item_name_rec_node": ItemNameRecognitionNode(),
        "bge_embedding_node": BgeEmbeddingNode(),
        "import_milvus_node": ImportMilvusNode(),
    }
    #知识点：定义字典字典名 = {键1: 值1}

    # 3.创建图实例
    import_graph = StateGraph(ImportGraphState)
    for key,node in nodes.items():
        # 是元组，key代表节点前面的“”，node是后面的节点
        import_graph.add_node(key,node)
    # 知识点1：字典遍历方式（3）
    #       1.key遍历//2.value遍历// 3.获取所有值如上
    # 知识点2：元组解包，两个值放入一个元组，name, age = data，data是("张三", 20)


    # 4.添加边
    import_graph.set_entry_point("entry_node")
    # 第一个为选择分支————条件边
    import_graph.add_conditional_edges(
        "entry_node",
        load_file_route,
        {
            "pdf_to_md_node": "pdf_to_md_node",
            "md_img_node": "md_img_node",
            END: END,
        },
    )
    import_graph.add_edge("pdf_to_md_node", "md_img_node")
    import_graph.add_edge("md_img_node", "document_split_node")
    import_graph.add_edge("document_split_node", "item_name_rec_node")
    import_graph.add_edge("item_name_rec_node", "bge_embedding_node")
    import_graph.add_edge("bge_embedding_node", "import_milvus_node")
    import_graph.add_edge("import_milvus_node", END)

    # 5.编译图
    compiled_graph = import_graph.compile()
    return compiled_graph

def run_import_graph(inputState: ImportGraphState) ->ImportGraphState:
    #此处为什么要用箭头？
    '''
    inputState:{
        import_file_path:"",  # 导入文件路径
        file_dir:""    # 导入文件目录
    }
    '''
    # 获取编译图对象
    compiled_graph = create_import_graph()
    # 打印ASCII线框图
    compiled_graph.get_graph().print_ascii()

    #创建图输入state
    # init_state = create_default_state(inputState)

    #运行图
    final_state = None
    for event in compiled_graph.stream(inputState):
        for node_name,process_state in event.items(): # 每个节点执行任务后，都会封装成事件对象，可以获取节点名称
            print(f"Node:{node_name},Event:{process_state}")
            final_state = process_state

    print(f"最终状态：", final_state)
    return final_state

#测试
if __name__ == "__main__":
    input_state = {
        "import_file_path":r"D:\ai_models\doc\万用表RS-12的使用.pdf",  # 导入文件路径
        "file_dir":r"D:\ai_models\temp_dir"    # 导入出文件目录
    }

    final_state = run_import_graph(input_state)



     
