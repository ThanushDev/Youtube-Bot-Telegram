FROM python:3.9

WORKDIR /app

# YouTube Downloader එකට අවශ්‍ය ffmpeg මෙතැනදී ස්ථාපනය වේ
RUN apt-get update && apt-get install -y ffmpeg

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# බොට් එක පණගැන්වීමේ විධානය
CMD ["python3", "-m", "bot"]