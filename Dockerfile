FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 复制项目文件
COPY . .

# 安装 git
RUN apt-get update && apt-get install -y git

# 安装依赖
RUN pip install --upgrade pip && \
    pip install uv && \
    uv sync --all-extras --index-strategy unsafe-best-match

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["uv", "run", "main.py", "serve"]
