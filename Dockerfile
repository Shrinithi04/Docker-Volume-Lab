FROM python:3.10-slim

WORKDIR /appdocker-volume-lab

COPY script1.py .
COPY script2.py .

CMD ["python", "script1.py"]
