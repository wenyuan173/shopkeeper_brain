import os
import subprocess
import sys
from pathlib import Path

from dotenv import dotenv_values

# 从项目 .env 读取解析所需的配置。
config = dotenv_values(Path(__file__).resolve().parents[1] / ".env")
env = os.environ.copy()
for key in ("MODELSCOPE_CACHE", "HF_HOME", "MINERU_MODEL_SOURCE"):
    if config.get(key):
        env[key] = config[key]

# MinerU 4 的模型目录需要单独设置。
env["MINERU_MODEL_BASE_DIR"] = env["MODELSCOPE_CACHE"]
env["MODELSCOPE_OFFLINE"] = "1"
env["HF_HUB_OFFLINE"] = "1"
env["TRANSFORMERS_OFFLINE"] = "1"
env["PYTHONUNBUFFERED"] = "1"
env["PYTHONIOENCODING"] = "utf-8"
for key in ("MINERU_MODEL_SOURCE", "MODELSCOPE_OFFLINE", "MODELSCOPE_CACHE",
            "MINERU_MODEL_BASE_DIR", "HF_HOME"):
    print(f"{key} = {env.get(key)}", flush=True)

pdf = Path("D:/ai_models/doc/hak180产品安全手册.pdf")
# 单独使用目录，保留原来的 output 文件。
output = pdf.parent / "mineru_output" / pdf.stem / (pdf.stem + ".md")
output.parent.mkdir(parents=True, exist_ok=True)
mineru = Path(sys.executable).with_name("mineru-kit.exe")

# 直接在子进程解析，进度和错误信息都能从 stdout 读取。
proc = subprocess.Popen(
    args=[str(mineru), "parse", str(pdf), "--tier", "basic", "-v", "-o", str(output)],
    env=env,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    encoding="utf-8",
    errors="replace",
    bufsize=1,
)

for line in proc.stdout:
    print(line.rstrip(), flush=True)

return_code = proc.wait()
if return_code == 0:
    if not output.is_file() or not output.stat().st_size:
        raise SystemExit("没有生成有效的 Markdown 文件")
    print(f"Markdown 已保存到 {output}")
print(return_code)
sys.exit(return_code)
