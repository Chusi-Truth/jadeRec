FROM python:3.11-slim

# Build arguments: 默认使用清华镜像站点作为加速源，可在构建时覆盖
ARG APT_MIRROR=mirrors.tuna.tsinghua.edu.cn
ARG PIP_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple

ENV PIP_INDEX_URL=${PIP_INDEX_URL}
ENV PIP_NO_CACHE_DIR=1

WORKDIR /app

# Use faster domestic apt and pip mirrors during build to accelerate installs.
# Replace debian apt sources (deb.debian.org / security.debian.org) with chosen mirror.
RUN set -eux; \
	if [ -f /etc/apt/sources.list ]; then \
		sed -i 's|http://deb.debian.org/debian|http://${APT_MIRROR}|g' /etc/apt/sources.list || true; \
		sed -i 's|http://security.debian.org/debian-security|http://${APT_MIRROR}|g' /etc/apt/sources.list || true; \
	fi; \
	apt-get update -y && apt-get install -y --no-install-recommends \
		build-essential ca-certificates curl && \
	rm -rf /var/lib/apt/lists/*

# Copy requirements and install using the specified PyPI mirror
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt -i ${PIP_INDEX_URL}

# Copy application source
COPY app /app

EXPOSE 8000

# Use uvicorn to serve the FastAPI app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
