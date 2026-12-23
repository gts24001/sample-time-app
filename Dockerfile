FROM python:3.12-slim

RUN groupadd -g 799 nyu && \
    useradd -r -u 999 -g nyu nyu

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=nyu:nyu run.py .

USER nyu

EXPOSE 8080

CMD [ "python", "./run.py" ]
