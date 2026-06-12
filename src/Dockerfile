FROM selenium/standalone-chrome:126.0-20250808

USER root

RUN apt-get update && \
    apt-get install -y --no-install-recommends python3 python3-pip

USER seluser

WORKDIR /app

COPY lead-gen-agent/ .

RUN pip install --no-cache-dir -r requirements.txt

CMD ["sh", "-c", "adk web --host 0.0.0.0 --port 8080"]