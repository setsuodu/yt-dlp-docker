FROM python:3.11-alpine
WORKDIR /app
RUN pip install --no-cache-dir flask yt-dlp
COPY app.py .
RUN mkdir -p downloads
EXPOSE 8080
CMD ["python", "app.py"]