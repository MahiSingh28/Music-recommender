from flask import Flask, render_template, Response, jsonify
from camera import VideoCamera
from spotify_service import create_playlist_for_mood

app = Flask(__name__)

current_emotion = None
latest_tracks = []
playlist_url_global = None   # 👈 store Spotify URL

@app.route('/')
def index():
    return render_template('index.html')

def gen(camera):
    global current_emotion
    while True:
        frame, emotion = camera.get_frame()
        current_emotion = emotion
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')

@app.route('/video_feed')
def video_feed():
    return Response(
        gen(VideoCamera()),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

@app.route('/generate_playlist')
def generate_playlist():
    global latest_tracks, playlist_url_global

    if current_emotion is None:
        return jsonify({"error": "No emotion detected yet"}), 400

    # create playlist ONLY when button is clicked
    playlist_url, latest_tracks = create_playlist_for_mood(current_emotion)
    playlist_url_global = playlist_url

    return jsonify({
        "playlist_url": playlist_url
    })

@app.route('/songs')
def songs():
    return jsonify(latest_tracks)

@app.route('/playlist_url')
def playlist_url():
    return jsonify({"url": playlist_url_global})

if __name__ == '__main__':
    app.run(debug=True)
