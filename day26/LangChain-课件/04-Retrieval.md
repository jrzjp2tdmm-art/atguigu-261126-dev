# Retrieval

## RAG介绍

### 大模型的局限

##### 知识滞后

LLM 因其具有海量参数，需要花费相当的物力与时间成本进行预训练和微调，同时商用 LLM 还需要进行各种安全测试与风险评估等。因此 LLM 会存在知识滞后的问题。

##### 知识缺失

在专有领域，LLM 无法学习到所有的专业知识细节，因此在面向专业领域知识的提问时，无法给出可靠准确的回答。

##### 幻觉

LLM 在生成回答时，可能会“胡言乱语”，这种现象称之为 LLM 的“幻觉”。“幻觉”可以体现为错误陈述、编造事实、错误的复杂推理或者复杂语境下理解能力不足等。

“幻觉”产生的原因：

训练知识存在偏差，这些错误信息被 LLM 学习后在输出中复现

LLM 训练时过度泛化，将普通的模式应用在特定场合导致不准确输出

- LLM 本身没有真正学习到训练数据中深层次的含义，导致在一些需要深入理解或复杂推理的任务中出错

- LLM 缺乏某些领域的相关知识，在面临这些领域的相关问题时编造不存在的信息

- 大模型生成内容的不可控，尤其是在金融和医疗领域等领域，一次金额评估的错误，一次医疗诊断的失误，哪怕只出现一次都是致命的。但这些错误对于非专业人士来说难以辨识。目前还没有能够百分之百解决这种情况的方案。

### 什么是RAG

为了改善大模型在时效性、可靠性与准确性方面的不足，各种针对 LLM 优化的方法应运而生。RAG（Retrieval-Augmented Generation，检索增强生成）就是其中一种被广泛研究和应用的优化架构。

RAG 的基本思想为：将传统的生成式大模型和实时信息检索技术相结合，为大模型补充来自外部的相关数据和上下文，来帮助大模型生成更加准确可靠的内容。这使得大模型在生成内容时可以依赖实时与个性化的数据和知识，而非仅仅依赖训练知识。就相当于在大模型回答时给它一本参考书。

![image29](images_final/image29.png)

可以说，当应用需求集中在利用大模型去回答特定私有领域的知识，且知识库足够大时，那么除了微调大模型外，RAG 就是非常有效的一种解决方案。LangChain 对这一流程提供了解决方案。

### RAG优缺点

##### RAG的优点

- 相比提示词工程，RAG 有更丰富的上下文和数据样本，可以不需要用户提供过多的背景描述，就能生成比较符合用户预期的答案。

- 相比于模型微调，RAG 可以提升问答内容的时效性和可靠性。

- 在一定程度上保护了业务数据的隐私性。

##### RAG的缺点

- 由于每次问答都涉及外部系统数据检索，因此 RAG 的响应时延相对较高。

- 引用的外部知识数据会消耗大量的模型 Token 资源。

### RAG流程

典型的RAG有两个主要流程：

索引：从数据源提取数据，构建索引。

检索生成：接受用户查询并从索引中检索相关数据，然后将其传递给模型。。

索引阶段：

从各种数据源加载数据➡️

将文档切分为小块➡️

对文本块进行嵌入➡️

存储嵌入向量。

![image30](images_final/image30.png)

检索生成阶段：

根据用户输入，使用检索器从存储中检索相关文本块➡️

大模型使用包含问题和检索结果的提示生成回答。

![image31](images_final/image31.png)

## 文档加载

数据源可能包含多种格式的文件，如文本文档、Markdown，PDF 等。因此我们首先需要对各种格式的文件进行处理。LangChain 实现和集成了众多文档加载器，方便从不同格式的文件中加载数据。可在 https://docs.langchain.com/oss/python/integrations/document_loaders 查看所有集成的文档加载器。

LangChain 所有文档加载器都实现了 BaseLoader 接口，接口提供了通用的 load（一次加载所有文档） 与 lazy_load（以延迟方式加载文档） 方法，用于从数据源加载数据并处理为 Document 对象。

LangChain 实现了 Document 抽象，用于表示文本单元及其元数据，它包含三个属性：

- page_content：文本内容字符串。

- metadata：包含元数据的字典，如文档的来源等。

- id：可选，文档标识符。

### 加载 TXT

```python
# pip install langchain_community
from langchain_community.document_loaders import TextLoader

docs = TextLoader(
    file_path="assets/sample.txt",  # 文件路径
    encoding="utf-8",  # 文件编码方式
).load()  # 返回List[Document]

print(docs)
# [Document(metadata={'source': 'asset/sample.txt'}, page_content='...')]
```

### 加载 CSV

```python
# pip install langchain_community
from langchain_community.document_loaders.csv_loader import CSVLoader

# 加载所有列
docs = CSVLoader(
    file_path="assets/sample.csv",  # 文件路径
).load()  # 返回List[Document]

print(docs)

# 加载部分列
docs = CSVLoader(
    file_path="assets/sample.csv",  # 文件路径
    metadata_columns=["title", "author"],  # 将指定列作为元数据
    content_columns=["content"],  # 将指定列作为内容
).load()  # 返回List[Document]

print(docs)
```

### 加载 JSON

LangChain 实现了 JSONLoader，用来将 JSON 和 JSONL 数据转换为 LangChain 文档对象。它使用指定的 jq 模式来解析 JSON 文件，从而将特定字段提取到 LangChain 文档的内容和元数据中。

如果要从 JSON Lines 文件加载文档，需传递 json_lines=True。

常见 jq schema 参考：

```python
JSON        -> [{"text": ...}, {"text": ...}, {"text": ...}]
jq_schema   -> ".[].text"

JSON        -> {"key": [{"text": ...}, {"text": ...}, {"text": ...}]}
jq_schema   -> ".key[].text"

JSON        -> ["...", "...", "..."]
jq_schema   -> ".[]"
```

详细用法可参考 https://jqlang.org/manual/#basic-filters。

举例：提取所有字段

```python
# pip install langchain_community jq
from langchain_community.document_loaders import JSONLoader

# 提取所有字段
docs = JSONLoader(
    file_path="assets/sample.json",  # 文件路径
    jq_schema=".",  # 提取所有字段
    text_content=False,  # 提取内容是否为字符串格式
).load()

print(docs)
```

举例：提取指定字段中的内容

```python
# pip install langchain_community jq
from langchain_community.document_loaders import JSONLoader

# 提取指定字段中的内容
docs = JSONLoader(
    file_path="assets/sample.json",  # 文件路径
    jq_schema=".data.items[]",  # 提取data.items中的数据
    text_content=False,  # 提取内容是否为字符串格式
).load()

print(docs)

docs = JSONLoader(
    file_path="assets/sample.json",  # 文件路径
    jq_schema=".data.items[].content",  # 提取data.items[].content中的数据
).load()

print(docs)

docs = JSONLoader(
    file_path="assets/sample.json",  # 文件路径
    jq_schema="""
        .data.items[] | {
            author,
            created_at,
            content: (.title + "\n" + .content)
        }
    """,  # 提取data.items中指定字段的数据
    text_content=False,  # 提取内容是否为字符串格式
).load()

print(docs)
```

### 加载 HTML 网页

```python
# pip install langchain_community beautifulsoup4
import os
# 导入任何 langchain 组件之前，第一时间设置 UA
os.environ["USER_AGENT"] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"

from langchain_community.document_loaders import WebBaseLoader

# 先不加任何过滤，拿完整网页内容，验证是否能正常获取
loader = WebBaseLoader(
    web_paths=("https://www.atguigu.com",)
)

docs = loader.load()
print("=== 内容长度 ===", len(docs[0].page_content))
print(docs[0].page_content[:500])  # 只打印前500字，看是不是正常正文
```

### 加载 Markdown

可以使用 Unstructured 文档加载器来加载多种类型的文件，关于如何在 LangChain 中使用 unstructured 生态系统，可参考这里。

可使用 UnstructuredMarkdownLoader 加载 Markdown 文件，需要 unstructured 包。

```python
# pip install langchain_community unstructured[md]
from langchain_community.document_loaders import UnstructuredMarkdownLoader

docs = UnstructuredMarkdownLoader(
    # 文件路径
    file_path="assets/sample.md",
    # 加载模式:
    #   single 返回单个Document对象
    #   elements 按标题等元素切分文档
    mode="elements",
).load()

print(docs)
```

### 加载 Doc/Docx

```python
# pip install langchain_community unstructured[docx]
from langchain_community.document_loaders import UnstructuredWordDocumentLoader

docs = UnstructuredWordDocumentLoader(
    # 文件路径
    file_path="assets/sample.docx",
    # 加载模式:
    #   single 返回单个Document对象
    #   elements 按标题等元素切分文档
    mode="single",
).load()

print(docs)
```

### 加载 PDF

PDF 存在多种来源格式，包括扫描版（图片 PDF）、电子文本版、混合版。并且布局格式也多种多样，包括单列布局、双列布局甚至竖排文本布局。并且包含段落、标题、页眉页脚、表格、数学公式、化学式、特殊符号、图片等各种元素。

因此，PDF 解析存在很多挑战。对于复杂 PDF，需要进行文本提取、布局检测、表格解析、公式识别等处理。

##### PyPDFLoader

```python
# pip install langchain_community
from langchain_community.document_loaders import PyPDFLoader

docs = PyPDFLoader(
    # 文件路径，支持本地文件和在线文件链接，如"https://arxiv.org/pdf/alg-geom/9202012"
    file_path="assets/sample.pdf",
    # 提取模式:
    #   plain 提取文本
    #   layout 按布局提取
    extraction_mode="plain",
).load()

print(docs)
```

##### UnstructuredPDFLoader

UnstructuredPDFLoader是对 unstructured 库的封装。支持布局识别与 OCR 提取文字。

使用UnstructuredPDFLoader，需要先下载 Poppler 和 Tesseract OCR。

Poppler 是一个开源的 PDF 文档处理库，用于渲染、解析和操作 PDF 文件。下载解压后将 .../poppler-24.08.0/Library/bin 添加到环境变量 Path 中即可。

Tesseract OCR 用于提取图片中的文字，在安装时需要选择 Additional language data(download) 来添加中文语言包。

![image32](images_final/image32.png)

安装后，将安装时设置的安装目录添加到环境变量 Path 中。

举例：

```python
# pip install unstructured[local-inference]
from langchain_community.document_loaders import UnstructuredPDFLoader

docs = UnstructuredPDFLoader(
    file_path="assets/sample.pdf",  # 文件路径
    # 加载模式:
    #   single: 返回单个Document对象
    #   elements: 按标题等元素切分文档
    mode="elements",
    # 加载策略:
    #   fast: pdfminer 提取并处理文本
    #   ocr_only: 转换为图片并进行 OCR
    #   hi_res: 识别文档布局，将OCR 输出与 pdfminer 输出融合
    strategy="hi_res",
    # 推断表格结构:仅 hi_res 下起效，如果为 True 则会在表格元素的元数据中添加 text_as_html
    infer_table_structure=True,
    # OCR 使用的语言: eng 英文，chi_sim 中文简体。语言列表参考 https://github.com/tesseract-ocr/langdata
    languages=["eng", "chi_sim"],
    # 更多参数详见 https://github.com/Unstructured-IO/unstructured/blob/main/unstructured/partition/pdf.py
).load()

print(docs)
```

##### MinerU

MinerU 提供了 PDF、Word、PPT、图片等文件的解析，支持图像提取、OCR、公式、表格解析等功能。

调用在线服务：https://mineru.net/apiManage/docs。可以从本地批量上传文件进行解析，并接收解析结果。

```python
# MinerU API密钥（注意：不要硬编码密钥到公开代码，生产环境建议使用环境变量）
# sk-Omlm1szENvJ8FDVG3AC0X4ZQLevyycNkJkwJ9qlegpUsltSC

import os
import requests


def upload_files(file_paths: list[str]) -> str:
    """
    批量上传文件到MinerU服务
    1. 先请求接口获取预签名上传URL
    2. 使用PUT请求把本地文件上传到预签名地址
    :param file_paths: 本地文件路径列表
    :return: batch_id 批量任务ID，后续轮询结果需要使用该ID；异常返回None
    """
    # MinerU批量获取上传地址接口
    url = "https://mineru.net/api/v4/file-urls/batch"
    api_key = "sk-9oDpjzojQeeH93gv1eKXMlm1Efs2HB6ALc6M1E42NyebjW5Q"
    # 请求头，身份认证+JSON格式
    header = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    # 组装每个文件的元信息
    files_info = [
        {
            "name": os.path.basename(file_path),  # 提取文件名
            "is_ocr": True,                       # 开启OCR识别，扫描版PDF必须打开
            "data_id": f"file_{i}",               # 每个文件的唯一业务标识，用于后续结果匹配
        }
        for i, file_path in enumerate(file_paths)
    ]

    # 请求参数：文档解析配置 + 文件元信息
    data = {
        "enable_formula": True,    # 开启数学公式识别
        "enable_table": True,       # 开启表格识别
        "language": "ch",           # 文档语言 ch中文 en英文
        "files": files_info,
    }

    try:
        # POST请求，申请一批预签名上传地址
        response = requests.post(url, headers=header, json=data)
        # HTTP状态码200代表网络请求成功
        if response.status_code == 200:
            result = response.json()
            print("response success. result:{}".format(result))
            # code=0代表业务成功，拿到batch_id和各个文件的上传url
            if result["code"] == 0:
                batch_id = result["data"]["batch_id"]
                urls = result["data"]["file_urls"]
                print("batch_id:{}\nurls:{}".format(batch_id, urls))

                # 循环：读取本地文件，PUT上传到预签名URL
                for i in range(0, len(urls)):
                    with open(file_paths[i], "rb") as f:
                        res_upload = requests.put(urls[i], data=f)
                        if res_upload.status_code == 200:
                            print(f"{urls[i]} upload success")
                        else:
                            print(f"{urls[i]} upload failed")
                return batch_id
            else:
                # API业务返回错误，打印错误信息
                print("apply upload url failed,reason:{}".format(result.msg))
        else:
            # HTTP非200，打印状态码与原始响应
            print(
                "response not success. status:{} ,result:{}".format(
                    response.status_code, response
                )
            )
    except Exception as err:
        # 捕获网络异常、解析异常等
        print(err)


def download_files(batch_id):
    """
    批量获取解析任务结果，轮询直到全部任务完成/失败
    :param batch_id: 上传阶段返回的批量任务ID
    输出：解析后的zip包保存到 parsed_files 文件夹
    """
    # 没有文件夹就自动创建
    os.makedirs("parsed_files", exist_ok=True)
    # 批量任务结果查询接口
    url = f"https://mineru.net/api/v4/extract-results/batch/{batch_id}"
    # 注意：这里代码读取环境变量，和upload_files写死api_key不一致，生产建议统一用环境变量
    api_key =  "sk-9oDpjzojQeeH93gv1eKXMlm1Efs2HB6ALc6M1E42NyebjW5Q"
    header = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    failed_files = set()  # 存储处理失败的文件信息
    done_files = set()    # 存储处理完成的文件信息

    # 轮询循环：等待所有文件处理结束（done / failed）
    while True:
        # 请求获取当前批次所有文件的处理状态
        res = requests.get(url, headers=header)
        extract_results = res.json()["data"]["extract_result"]

        for result in extract_results:
            if result["state"] == "failed":
                # 文件解析失败，加入失败集合
                failed_files.add(str(result))
            elif result["state"] == "done":
                # 文件解析完成，下载完整结果zip包
                done_files.add(str(result))
                full_zip_url = result["full_zip_url"]
                # stream=True流式下载，适合大文件，不会一次性读入内存
                res_download = requests.get(full_zip_url, stream=True)
                # 保存zip到本地，文件名拼接原文件名+data_id防止重名覆盖
                with open(
                    f"parsed_files/{result['file_name']}_{result['data_id']}.zip", "wb"
                ) as f:
                    for chunk in res_download.iter_content(chunk_size=1024):
                        f.write(chunk)

        # 退出条件：失败+完成的文件总数 = 总文件数，全部处理完毕跳出循环
        if len(failed_files) + len(done_files) == len(extract_results):
            break

    # 打印失败、成功的文件信息
    for i in failed_files:
        print(i)
    for i in done_files:
        print(i)


# ----------------主程序入口----------------
# 需要解析的本地PDF文件路径
file_paths = ["../asset/sample.pdf"]
# 1.上传文件，拿到batch_id
batch_id = upload_files(file_paths)
# 2.轮询等待解析完成，下载结果zip包
download_files(batch_id)
```

## 文档切分

### 为什么切分

获取 Document 对象后，需要将其切分成 Chunk。之所以要进行切分是出于以下考虑：

- 后续需要根据提问检索出相关的内容放入 Prompt，如果答案出现在某一个 Document 对象中，那么将检索到的整个 Document 对象直接放入 Prompt 中并不是最优的选择，因为 Document 可能包含非常多无关的信息，这些无效信息会干扰大模型的生成。

有研究发现，尽管大模型能够处理长文本输入，但它们在利用长上下文方面存在显著不足。尤其是在多文档问答和键值检索等任务中，当相关信息位于输入文本的中间时，模型的性能显著下降。这种现象表明，当前的语言模型在长输入上下文中未能充分利用信息，尤其是位于中间部分的信息。

- 大模型存在最大输入的 Token 限制，如果一个 Document 非常大，在输入大模型时会被截断，导致信息缺失。

基于此，一个方法是将完整的 Document 进行分块处理（Chunking），将 Document 切分为一个个小块（Chunk）。无论是在存储还是检索过程中，都将以这些块为基本单位，这样能有效地避免内容噪声干扰和超出最大 Token 的问题。

### 切分策略

- 按照固定字符数或 Token 数来切分，但可能会在不适当的位置切断句子。

- 递归使用多个分隔符切分，同时尽量保证字符数或 Token 数不超出限制。能保证不切断完整的句子。

- 语义切分：根据文本的语义内容切分，旨在保持相关信息的集中和完整，适用于需要高度语义保持的场景。但处理速度较慢，且可能出现不同块之间长度极不均衡的情况。具体切分过程为：将相邻的几个句子拼成一个句组。对所有句组进行嵌入，并比较嵌入向量的距离，找到语义变化大的位置，根据阈值确定切分点（比如计算相邻句子嵌入向量的余弦距离，取距离分布的第 N 百分位值作为阈值，高于此值则切分）。按照切分点切分出若干个语义段，并合并某些长度很短的语义段。

### RecursiveCharacterTextSplitter

RecursiveCharacterTextSplitte（递归字符文本切分器）是最常用的切分器，它由一个字符列表作为参数，默认列表为 ["\n\n", "\n", " ", ""]，并且会尝试按顺序使用这些字符进行切分，直到块足够小。由此尽可能地将所有段落（然后是句子，最后是词）保持在一起，因为这些段落通常看起来是语义上最相关的文本片段。

同时为了保证段之间语义完整，可以设置每个块之间有一部分重叠。

![image33](images_final/image33.png)

举例：

```python
# pip install langchain-text-splitters
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredWordDocumentLoader

# 加载文档
docs = UnstructuredWordDocumentLoader(
    file_path="assets/sample.docx", mode="single"
).load()

# 切分为文本块
chunks = RecursiveCharacterTextSplitter(
    separators=["\n\n", "\n", "。", "！", "？", "……", "，", ""],  # 分隔符列表
    chunk_size=400,  # 每个块的最大长度
    chunk_overlap=50,  # 每个块重叠的长度
    length_function=len,  # 可选：计算文本长度的函数，默认为字符串长度，可自定义函数来实现按 token 数切分
    add_start_index=True,  # 可选：块的元数据中添加此块起始索引
).split_documents(docs)

print(chunks)
```

## 文档嵌入

使用嵌入模型生成文档的嵌入向量，后续检索时用于与查询的嵌入向量进行相似度计算。

![image34](images_final/image34.png)

2018年谷歌推出的 BERT 能够将文本嵌入为简单的向量表示，但是 BERT 并未针对有效生成句子嵌入进行优化，由此促使了 Sentence-BERT 的诞生。Sentence-BERT 调整了 BERT 的架构以及预训练任务以生成包含语义的句子嵌入向量，这些嵌入向量可以通过余弦相似度等相似性指标轻松进行比较，大大降低了查找相似句子等任务的计算开销。

常用嵌入模型：

| 模型 | 机构 | 描述 |
| --- | --- | --- |
| bge-large-zh | 北京智源研究院（BAAI） | 开源，向量维度1024，序列长度512 |
| bge-base-zh | BAAI | 开源，向量维度768，序列长度512 |
| bge-small-zh | BAAI | 开源，向量维度512，序列长度512 |
| bge-m3 | BAAI | 开源，多语言，向量维度1024，序列长度8192 |
| text-embedding-3-small | OpenAI | 多语言，向量维度1536，序列长度8192 |
| text-embedding-3-large | OpenAI | 多语言，向量维度3072，序列长度8192 |

举例：

```python
# pip install sentence-transformers langchain_huggingface
import os
from langchain_huggingface import HuggingFaceEmbeddings

# 加载嵌入模型
embed_model = HuggingFaceEmbeddings(
    model_name=os.path.expanduser("~/models/bge-base-zh-v1.5")
)

# 单文本嵌入
query = "你好，世界"
print(embed_model.embed_query(query))

# 多文本嵌入
docs = ["你好，世界", "你好，世界"]
print(embed_model.embed_documents(docs))
```

## 向量存储

### 向量数据库的理解

假设你是一名摄影师，拍了大量的照片。为了方便管理和查找，你决定将这些照片存储到一个数据库中。传统的关系型数据库（如 MySQL、PostgreSQL 等）可以帮助你存储照片的元数据，比如拍摄时间、地点、相机型号等。

但是，当你想要根据照片的内容（如颜色、纹理、物体等）进行搜索时，传统数据库可能无法满足你的需求，因为它们通常以数据表的形式存储数据，并使用查询语句进行精确搜索。那么此时，向量数据库就可以派上用场。

我们可以构建一个多维的空间使得每张照片特征都存在于这个空间内，并用已有的维度进行表示，比如时间、地点、相机型号、颜色….此照片的信息将作为一个点，存储于其中。以此类推，即可在该空间中构建出无数的点，而后我们将这些点与空间坐标轴的原点相连接，就成为了一条条向量，当这些点变为向量之后，即可利用向量的计算进一步获取更多的信息。当要进行照片的检索时，也会变得更容易更快捷。

注意，在向量数据库中进行检索时，并不是检索唯一的匹配结果，而是查询和目标向量最为相似的一些向量，具有模糊性。

延伸思考一下，只要对图片、视频、商品等素材进行向量化，就可以实现以图搜图、视频相关推荐、相似商品推荐等功能。

### 常用的向量数据库

LangChain提供了众多向量存储的集成，包括开源的本地向量存储与云托管的私有向量存储。并公开了一个标准接口，可以轻松地在向量存储之间进行交换。

常用向量数据库：

| 向量数据库 | 描述 |
| --- | --- |
| FAISS | 一个用于高效相似性搜索和密集向量聚类的库 |
| Chroma | 开源的轻量级向量数据库，有极简的 API |
| Milvus | 开源的专为向量搜索设计的云原生数据库。性能强悍，功能丰富。覆盖轻量级的原型开发到十亿级向量的大规模生产系统 |
| Pgvector | 开源关系型数据库 PostgreSQL 的扩展，为PostgreSQL增加了向量数据类型和相似性搜索功能 |
| Redis | 开源内存数据结构存储，现已原生支持向量相似性搜索功能 |
| Elasticsearch | 开源分布式搜索和分析引擎，提供了一个基于文档的数据库，结构化、非结构化和向量数据通过高效的列式存储统一管理 |

这里我们使用 Milvus 作为向量存储。

### Milvus 介绍

Milvus 通过 数据库—Collections—实体 的结构管理数据。Collections 和实体就类似关系型数据库中的表和记录。具体来说，Collection 是一个二维表，具有固定的列和变化的行。每列代表一个字段，每行代表一个实体。

![image35](images_final/image35.png)

Collection 通过 Collection Schema 来定义有哪些字段以及字段的类型、索引等。一个 Collection Schema 有一个主键、最多四个向量字段和若干标量字段。

主键用于唯一标识一个实体，只接受 Int64 或 VarChar 值。插入实体时，默认情况下应包含主键值。但是，如果在创建 Collections 时启用了 AutoId，Milvus 将在插入数据时生成主键值，此时插入的实体中不应包含主键值。

向量字段用于存储文本、图像和音频等非结构化数据类型的嵌入，可以是密集向量、稀疏向量或二进制向量。通常，密集向量用于语义搜索，而稀疏向量则更适合全文或词性匹配。

标量字段通常用来存储一些元数据，并可以在搜索时通过元数据进行过滤，以提高搜索结果的正确性。

| 字段类型 | 字段类型 | 字段 | 描述 |
| --- | --- | --- | --- |
| 向量字段 | 密集向量 | FLOAT_VECTOR | 32位浮点数列表 |
| 向量字段 | 密集向量 | FLOAT16_VECTOR | 16位半精度浮点数列表 |
| 向量字段 | 密集向量 | BFLOAT16_VECTOR | 16位浮点数列表，精度稍低，但指数范围与 Float32 相同 |
| 向量字段 | 密集向量 | INT8_VECTOR | 8位有符号整数向量 |
| 向量字段 | 稀疏向量 | SPARSE_FLOAT_VECTOR | 非零数字及其序列号列表 |
| 向量字段 | 二进制向量 | BINARY_VECTOR | 一个0和1的列表 |
| 标量字段 | 标量字段 | VARCHAR | 字符串 |
| 标量字段 | 标量字段 | BOOL | 存储true或false |
| 标量字段 | 标量字段 | INT | INT8、INT16、INT32、INT64 |
| 标量字段 | 标量字段 | FLOAT | 32位浮点数 |
| 标量字段 | 标量字段 | DOUBLE | 64位双精度浮点数 |
| 标量字段 | 标量字段 | ARRAY | 相同数据类型元素的有序集合 |
| 标量字段 | 标量字段 | JSON | 结构化的键值数据 |

索引是建立在数据之上的附加结构，可以加快搜索速度。不同字段数据类型适用不同的索引类型。比如 FLOAT_VECTOR 可使用 HNSW（分层导航小世界）索引，VARCHAR 可使用 INVERTED（反转）索引。详见https://milvus.io/docs/index-explained.md。

Milvus 提供了多个版本以在不同场景下选择合适的使用方式：

- Milvus Lite：本地轻量化运行，通过 pip install pymilvus[milvus-lite] 即可安装。但 Milvus Lite 有一些限制，比如 Milvus Lite 仅支持 FLAT 索引类型。无论在 Collections 中指定了哪种索引类型，它都使用 FLAT 类型。

- Milvus Standalone：单点部署，支持通过 Docker 部署。

- Milvus Distributed：分布式部署，支持在 Kubernetes 集群上部署。

### 创建 Collection

```python
# pip install pymilvus[milvus-lite] 
# pip install milvus-lite 
from pprint import pprint
from pymilvus import MilvusClient, DataType

# 实例化向量数据库客户端
client = MilvusClient(
    uri="./milvus_demo.db",  # 数据存储在本地当前目录下
)
# 创建 schema
def build_schema():
    return (
        MilvusClient.create_schema(
            # 自动分配主键
            auto_id=True,
            # 启用动态字段，未在 Schema 中声明的字段会以键值对的形式存储在这个动态字段
            enable_dynamic_field=True,
        )
        # 添加 id 字段，类型为整数，设置为主键
        .add_field(field_name="id", datatype=DataType.INT64, is_primary=True)
        # 添加 vector 字段，类型为浮点数向量，维度为 768
        .add_field(field_name="vector", datatype=DataType.FLOAT_VECTOR, dim=768)
        # 添加 text 字段，类型为字符串，最大长度为 1024
        .add_field(field_name="text", datatype=DataType.VARCHAR, max_length=1024)
        # 添加 metadata 字段，类型为 JSON
        .add_field(field_name="metadata", datatype=DataType.JSON)
    )

# 创建 index
def build_index():
    index_params = MilvusClient.prepare_index_params()
    index_params.add_index(
        field_name="vector",  # 建立索引的字段
        index_type="FLAT",  # 索引类型
        metric_type="L2",  # 向量相似度度量方式
    )
    return index_params

# 创建 collection
if client.has_collection(collection_name="demo_collection"):
    client.drop_collection(collection_name="demo_collection")
client.create_collection(
    collection_name="demo_collection",  # collection 名称
    schema=build_schema(),  # collection 的 schema
    index_params=build_index(),  # collection 的 index
)

# 查看 collection
print(client.list_collections())

print("*" * 100)

# 查看 collection 描述
pprint(client.describe_collection(collection_name="demo_collection"))
```

### 操作实体

##### 插入实体

```python
import os

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from pymilvus import MilvusClient
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredWordDocumentLoader

# 创建Milvus‑Lite客户端对象，连接本地向量数据库
client = MilvusClient(
    uri="./demo.db",  # uri指定本地数据库存放目录，当前项目下milvus_demo.db文件夹
)

# 创建Word文档加载器对象，指定要读取的docx文件路径
loader = UnstructuredWordDocumentLoader(
    file_path="assets/sample.docx",  # word文件路径
    mode="single",  # single模式：整个文档读取为1个Document对象，不按页面拆分
)
# 调用load()执行读取，返回Document对象列表，每个Document包含page_content(文本)、metadata(元数据)
docs = loader.load()

# 实例化递归字符文本分割器，用来切割长文本
text_splitter = RecursiveCharacterTextSplitter(
    # 分割符列表：从左到右优先使用，找不到就用下一个，最后空字符串强制切割
    separators=["\n\n", "\n", "。", "！", "？", "……", "，", ""],
    chunk_size=400,       # 每个文本块最大字符长度
    chunk_overlap=50,     # 相邻块重叠50个字符，避免一句话被切分到两个块丢失语义
)
# 对读取到的文档执行切分，返回切分后的多个Document对象列表
chunks = text_splitter.split_documents(docs)
# 实例化BGE中文嵌入模型对象，用于文本转向量
embed_model = HuggingFaceEmbeddings(
    # expanduser解析路径，加载本地bge-base-zh-v1.5模型文件夹
    model_name=os.path.expanduser("D:/课件/尚硅谷大模型/14_尚硅谷大模型技术之langchain/2.资料/bge-base-zh-v1.5")
)
# 取出每个chunk的page_content（文本内容），批量转为向量，得到向量列表
# embed_documents：批量对多个文本生成向量
embeddings = embed_model.embed_documents([chunk.page_content for chunk in chunks])
# 初始化空列表，用来存准备插入Milvus的数据
data = []
# 同时遍历文本块、对应向量，一一配对
for chunk, embedding in zip(chunks, embeddings):
    # 构造一条Milvus需要的字典记录
    row = {
        "vector": embedding,          # 文本对应的向量
        "text": chunk.page_content,   # 切分后的原始文本
        "metadata": chunk.metadata,   # 元数据，文档来源信息
    }
    # 把这条记录追加到data列表
    data.append(row)
# 批量插入数据到demo_collection集合中
res = client.insert(collection_name="demo_collection", data=data)
print(res)  # 打印插入返回结果，包含insert_count插入数量、ids自动生成的主键ID列表
```

##### 查询实体

```python
# 从pymilvus库导入MilvusClient，用于操作Milvus‑Lite本地向量数据库
from pymilvus import MilvusClient

# 创建Milvus‑Lite客户端实例，连接本地向量数据库
client = MilvusClient(
    uri="./milvus_demo.db",  # uri 指定本地数据库存放目录，会生成milvus_demo.db文件夹
)

# load_collection：把集合的索引加载进内存
# 新开脚本运行必须执行，否则get、query、search会报集合处于released状态
client.load_collection(collection_name="demo_collection")

# get方法：根据主键_id精确查询数据，ids参数填写要查询的主键编号
# output_fields：指定查询之后，返回哪些字段，这里返回text文本、metadata元数据
res = client.get(
    collection_name="demo_collection",
    ids=[1, 2],                      # 根据主键_id，查询id等于1和2的两条记录
    output_fields=["text", "metadata"], # 指定需要返回的字段，不写不会返回文本和元数据
)

print(res)

print("*" * 100)

# query方法：条件查询，可以写过滤表达式，不依赖向量，类似数据库的where条件
res = client.query(
    collection_name="demo_collection",
    # 过滤条件：JSON元数据里面source字段等于文档路径assets/sample.docx
    filter='metadata["source"] == "assets/sample.docx"',
    output_fields=["text", "metadata"], # 指定返回文本和元数据字段
    limit=2,                              # limit：最多返回满足条件的2条结果，不是取id=2
)

# 打印query查询返回的结果
# 注意：metadata字段返回的是字符串，不是python字典，需要ast.literal_eval解析
print(res)
```

##### 删除实体

```python
from pymilvus import MilvusClient

# 实例化向量数据库客户端
client = MilvusClient(
    uri="./milvus_demo.db",  # 数据存储在本地当前目录下
)

# 通过主键删除实体
res = client.delete(
    collection_name="demo_collection",
    ids=[1, 2],
)
print(res)

# 通过过滤条件(https://milvus.io/docs/zh/boolean.md)删除实体
res = client.delete(
    collection_name="demo_collection",
    filter='text LIKE "第%"',  # 使用 text 前缀过滤
)
print(res)
```

## 检索与生成

### 检索

检索阶段：用户输入查询➡️计算嵌入向量➡️在向量存储中检索相似向量➡️返回相似向量对应的内容。

![image36](images_final/image36.png)



| 度量                      | 关注点                             | 得分规律       | 值域                                      | 关键特点                                                     | RAG 文本场景是否推荐           |
| ------------------------- | ---------------------------------- | -------------- | ----------------------------------------- | ------------------------------------------------------------ | ------------------------------ |
| **L2 欧氏距离**           | 向量在空间的直线距离（位置）       | **越小越相似** | `[0,+∞)`                                  | 关注向量的绝对距离；向量长度会影响结果                       | 不优先推荐，多用于图像、空间点 |
| **IP 内积 Inner Product** | 向量夹角 + 向量模长（长度）        | **越大越相似** | 无固定范围                                | 同时受方向、向量长度影响；**向量归一化后，IP 等价于 COSINE** | 向量做归一化后可以用，速度略快 |
| **COSINE 余弦相似度**     | **只看夹角方向，完全忽略向量长度** | **越大越相似** | `[-1,1]`；1 完全相同，0 无关，-1 完全相反 | 只关心 “语义像不像”，不受文本长短带来向量模长干扰            | ✅**RAG 文本检索首选**          |

举例：检索过程

```python
import os

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from pymilvus import MilvusClient
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredWordDocumentLoader

# 创建Milvus‑Lite客户端对象，连接本地向量数据库
client = MilvusClient(
    uri="./milvus_demo.db",  # uri指定本地数据库存放目录，当前项目下milvus_demo.db文件夹
)

# 创建Word文档加载器对象，指定要读取的docx文件路径
loader = UnstructuredWordDocumentLoader(
    file_path="assets/sample.docx",  # word文件路径
    mode="single",  # single模式：整个文档读取为1个Document对象，不按页面拆分
)
# 调用load()执行读取，返回Document对象列表，每个Document包含page_content(文本)、metadata(元数据)
docs = loader.load()

# 实例化递归字符文本分割器，用来切割长文本
text_splitter = RecursiveCharacterTextSplitter(
    # 分割符列表：从左到右优先使用，找不到就用下一个，最后空字符串强制切割
    separators=["\n\n", "\n", "。", "！", "？", "……", "，", ""],
    chunk_size=400,       # 每个文本块最大字符长度
    chunk_overlap=50,     # 相邻块重叠50个字符，避免一句话被切分到两个块丢失语义
)
# 对读取到的文档执行切分，返回切分后的多个Document对象列表
chunks = text_splitter.split_documents(docs)
# 实例化BGE中文嵌入模型对象，用于文本转向量
embed_model = HuggingFaceEmbeddings(
    # expanduser解析路径，加载本地bge-base-zh-v1.5模型文件夹
    model_name=os.path.expanduser("D:/课件/尚硅谷大模型/14_尚硅谷大模型技术之langchain/2.资料/bge-base-zh-v1.5")
)
# 取出每个chunk的page_content（文本内容），批量转为向量，得到向量列表
# embed_documents：批量对多个文本生成向量
embeddings = embed_model.embed_documents([chunk.page_content for chunk in chunks])
# 初始化空列表，用来存准备插入Milvus的数据
data = []
# 同时遍历文本块、对应向量，一一配对
for chunk, embedding in zip(chunks, embeddings):
    # 构造一条Milvus需要的字典记录
    row = {
        "vector": embedding,          # 文本对应的向量
        "text": chunk.page_content,   # 切分后的原始文本
        "metadata": chunk.metadata,   # 元数据，文档来源信息
    }
    # 把这条记录追加到data列表
    data.append(row)
# 批量插入数据到demo_collection集合中
res = client.insert(collection_name="demo_collection", data=data)
print(res)  # 打印插入返回结果，包含insert_count插入数量、ids自动生成的主键ID列表

client.load_collection(collection_name="demo_collection")

def retrieval(query, embed_model, client):
    """检索并返回上下文"""
    query_embedding = embed_model.embed_query(query)  # 查询嵌入
    context = client.search(
        collection_name="demo_collection",  # collection 名称
        data=[query_embedding],  # 搜索的向量
        anns_field="vector",  # 进行向量搜索的字段
        # 度量方式：L2 欧氏距离/IP 内积/COSINE 余弦相似度
        search_params={"metric_type": "L2"},
        output_fields=["text", "metadata"],  # 输出字段
        limit=3,  # 搜索结果数量
    )
    return context

context = retrieval("不动产被占有了怎么办?", embed_model, client)
print(context)


```

向量相似性搜索算法：

ANN（近似近邻）和 KNN（最近邻）搜索是向量相似性搜索的常用方法。

在 KNN 搜索中，必须将向量空间中的所有向量与搜索请求中携带的查询向量进行比较，然后找出最相似的向量，费时费力。

而 ANN 搜索算法要求提供一个索引文件，记录向量 Embeddings 的排序顺序。当收到搜索请求时，使用索引文件作为参考，找到可能包含与查询向量最相似的向量嵌入的子组，根据指定的度量类型来测量查询向量与子组中的向量之间的相似度，根据与查询向量的相似度对组成员进行排序，并返回前 K 个成员。不过 ANN 搜索依赖于预建索引，搜索吞吐量、内存使用量和搜索正确性可能会因选择的索引类型而不同。

HNSW （分层导航小世界）是当下常用的一种基于图的索引算法，可以提高搜索高维浮点数向量时的性能。它具有出色的搜索精度和低延迟，但需要较高的内存开销来维护其分层图结构。该算法构建了一个多层图（类似不同缩放级别的地图），底层包含所有数据点，而上层则由从底层采样的数据点子集组成。在这种层次结构中，每一层都包含代表数据点的节点，节点之间由表示其接近程度的边连接。上层提供远距离跳转，以快速接近目标，而下层则进行细粒度搜索，以获得最准确的结果。其工作原理如下：

- 入口点：搜索从顶层的一个固定入口点开始，该入口点是图中的一个预定节点。

- 贪婪搜索：算法贪婪地移动到当前层的近邻，直到无法再接近查询向量为止。上层起到导航作用，作为粗过滤器，为下层的精细搜索找到潜在的入口点。

- 层层下降：一旦当前层达到局部最小值，算法就会利用预先建立的连接跳转到下层，并重复贪婪搜索。

- 最后细化：这一过程一直持续到最底层，在最底层进行最后的细化步骤，找出最近的邻居。

![image37](images_final/image37.png)

### 生成

```python
import os

from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from pymilvus import MilvusClient
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import UnstructuredWordDocumentLoader

# ---------------------- 1.初始化Milvus‑Lite本地向量数据库客户端 ----------------------
# MilvusLite是轻量版本，不需要启动独立服务，直接读写本地db文件
client = MilvusClient(
    uri="./milvus_demo.db",  # uri指定本地数据库存放路径，生成milvus_demo.db本地数据库文件
)

# ---------------------- 2.加载Word文档 ----------------------
# 创建Word文档加载器对象，读取docx格式文档
loader = UnstructuredWordDocumentLoader(
    file_path="assets/sample.docx",  # word文档文件路径
    mode="single",  # single模式：将整个文档读取为1个Document对象，不按页面拆分
)
# 调用load()执行文档读取，返回Document对象列表
# Document对象包含page_content(文档文本内容)、metadata(文档元数据，来源、页码等)
docs = loader.load()

# ---------------------- 3.文档文本切分 ----------------------
# 实例化递归字符文本分割器：专门处理长文档，把大文本切为多个小块(chunk)
text_splitter = RecursiveCharacterTextSplitter(
    # 分割符优先级列表：优先使用前面符号切分，切分失败再使用后面符号，最后空字符强制切割
    separators=["\n\n", "\n", "。", "！", "？", "……", "，", ""],
    chunk_size=400,       # 每个文本块最大字符长度
    chunk_overlap=50,     # 相邻文本块重叠50字符，防止一句话被切割拆分丢失上下文语义
)
# 对读取的完整文档执行切分，输出切分完成后的Document对象列表
chunks = text_splitter.split_documents(docs)

# ---------------------- 4.初始化Embedding嵌入模型 ----------------------
# BGE中文向量模型，把自然语言文本转为向量，用于向量检索
embed_model = HuggingFaceEmbeddings(
    # os.path.expanduser解析本地模型路径，读取本地下载好的bge-base-zh-v1.5模型文件夹
    model_name=os.path.expanduser("D:/课件/尚硅谷大模型/14_尚硅谷大模型技术之langchain/2.资料/bge-base-zh-v1.5")
)

# ---------------------- 5.文本块生成向量 ----------------------
# embed_documents：批量接口，一次性对多个文本生成向量
# 遍历每一个chunk，取出page_content文本内容，批量向量化
embeddings = embed_model.embed_documents([chunk.page_content for chunk in chunks])

# ---------------------- 6.组装Milvus插入数据格式 ----------------------
data = []  # 空列表，用来存放待插入向量库的数据
# zip同时遍历切分后的文本块 和 对应的向量，一一配对
for chunk, embedding in zip(chunks, embeddings):
    row = {
        "vector": embedding,          # 文本对应的向量数组
        "text": chunk.page_content,   # 切分后的原始文本片段
        "metadata": chunk.metadata,   # 文档元数据，记录文件来源信息
    }
    data.append(row)

# ---------------------- 7.批量写入Milvus向量库 ----------------------
# 将组装完成的数据批量插入集合demo_collection
res = client.insert(collection_name="demo_collection", data=data)
print(res)  # 打印插入返回结果，包含insert_count插入数量、ids自动生成的主键ID列表

# 将集合加载到内存，后续才可以执行向量搜索
client.load_collection(collection_name="demo_collection")


def retrieval(query, embed_model, client):
    """
    RAG检索函数：输入用户问题，完成向量检索，返回匹配的文档片段
    :param query: 用户原始提问字符串
    :param embed_model: 嵌入模型实例
    :param client: Milvus客户端实例
    :return: 向量库搜索返回的匹配文档结果
    """
    # embed_query：把用户查询语句转为查询向量
    query_embedding = embed_model.embed_query(query)
    # 执行向量相似度搜索
    context = client.search(
        collection_name="demo_collection",  # 要检索的集合名称
        data=[query_embedding],  # 用户问题生成的查询向量，列表格式传入
        anns_field="vector",  # 指定执行向量检索的字段名
        # metric_type度量方式：L2欧氏距离 / IP内积 / COSINE余弦相似度
        search_params={"metric_type": "L2"},
        output_fields=["text", "metadata"],  # 查询结果返回的字段，取出原文和元数据
        limit=3,  # 返回top3相似度最高的文档片段
    )
    return context


# 测试检索函数，模拟用户提问
context = retrieval("不动产被占有了怎么办?", embed_model, client)
print(context)


# ========== LLM生成链路：构建RAG完整Chain ==========
# 初始化大模型，使用openai兼容接口调用qwen3.8-max
llm = init_chat_model(
    model="qwen/qwen3.8-max",
    model_provider="openai",
    base_url=os.getenv("OPENAI_BASE_URL"),
    api_key=os.getenv("OPENAI_API_KEY")
)

# 构建Prompt模板：system设定任务，传入检索出来的参考上下文；human传入用户问题
template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "# 任务\n\n根据上下文参考，回答用户的问题。\n\n# 上下文参考\n\n{context}",
        ),
        ("human", "{query}"),
    ]
)

# 组装RAG执行链
rag_chain = (
    # RunnablePassthrough原样透传用户输入；lambda调用检索函数拿到检索上下文
    {
        "query": RunnablePassthrough(),
        "context": lambda x: retrieval(query=x, embed_model=embed_model, client=client),
    }
    | template       # 填充prompt模板
    | llm            # 送入大模型推理
    | StrOutputParser()  # 将模型输出转为普通字符串
)

# stream流式调用，逐块输出回答结果
res_chunks = rag_chain.stream(input="不动产被占有了怎么办?")
for chunk in res_chunks:
    print(chunk, end="", flush=True)
```

