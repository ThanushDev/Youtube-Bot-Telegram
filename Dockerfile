FROM python:3.9

WORKDIR /app

# අවශ්‍ය පද්ධති මෘදුකාංග ස්ථාපනය (ffmpeg YouTube downloader එකට අත්‍යවශ්‍යයි)
RUN apt-get update && apt-get install -y ffmpeg

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# බොට් එක පණගැන්වීම
CMD ["python3", "-m", "bot"]
