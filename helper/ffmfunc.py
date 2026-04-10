import subprocess as sp
import json

def probe(vid_file_path):
    command = ["ffprobe", "-loglevel", "quiet", "-print_format", "json", "-show_format", "-show_streams", vid_file_path]
    pipe = sp.Popen(command, stdout=sp.PIPE, stderr=sp.STDOUT)
    out, err = pipe.communicate()
    return json.loads(out)

def duration(vid_file_path):
    _json = probe(vid_file_path)
    if 'format' in _json:
        if 'duration' in _json['format']:
            return float(_json['format']['duration'])
    return 0