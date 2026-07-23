#基础镜像
FROM python:3.13-slim
#设置工作目录
WORKDIR /app
#安装poetry
RUN pip install poetry -i https://pypi.tuna.tsinghua.edu.cn/simple
#复制依赖文件
COPY pyproject.toml poetry.lock* ./
#安装依赖（不安装dev依赖，不创建虚拟环境)
RUN poetry config virtualenvs.create false \
    && poetry install --only main --no-root --no-interaction --no-ansi
#复制项目代码
COPY . .
#暴露端口
EXPOSE 8000
#启动命令
CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8000"]    