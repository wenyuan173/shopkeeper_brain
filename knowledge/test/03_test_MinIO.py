from minio import Minio

# 初始化客户端
client = Minio(
    "192.168.10.150:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False  # 是否使用https
)

if not client.bucket_exists("atai001"):
    client.make_bucket("atai001")

# 上传文件
client.fput_object(
    bucket_name="atai001",
    object_name="images/p1.jpg",  # Object名称含路径
    file_path="D:/ai_models/temp_dir/p1.jpg",  # 上传的本地文件路径
    content_type="image/jpeg"  # MIME类型
)

# 上传后访问地址
url = f"http://192.168.10.150:9000/atai001/images/p1.jpg"
print(url)
