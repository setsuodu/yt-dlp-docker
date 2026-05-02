from flask import Flask, request, render_template_string, send_from_directory
import subprocess, os

app = Flask(__name__)
DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

HTML = '''
<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>m3u8</title>
<style>body{margin:30px;font-family:sans-serif;}</style>
</head><body>
<h1>yt-dlp m3u8</h1>
<form method="post">
  URL: <input name="url" style="width:100%" placeholder="https://...m3u8" required><br><br>
  名称: <input name="name" style="width:100%" placeholder="video" required> (.mp4自动加)<br><br>
  <button type="submit">下载</button>
</form>
{% if msg %}<pre>{{ msg }}</pre>{% endif %}
</body></html>
'''

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        url = request.form['url'].strip()
        name = request.form['name'].strip()
        if not name.endswith('.mp4'): name += '.mp4'
        path = os.path.join(DOWNLOAD_DIR, name)
        
        try:
            out = subprocess.check_output([
                'yt-dlp', '-o', path, '--concurrent-fragments', '16', url
            ], stderr=subprocess.STDOUT, text=True, timeout=1800)
            return render_template_string(HTML, msg="✅ 完成\n" + out)
        except subprocess.CalledProcessError as e:
            return render_template_string(HTML, msg="❌ 失败\n" + e.output)
        except Exception as e:
            return render_template_string(HTML, msg="❌ 错误: " + str(e))
    return render_template_string(HTML)

@app.route('/d/<f>')
def down(f):
    return send_from_directory(DOWNLOAD_DIR, f, as_attachment=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)