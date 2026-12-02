
from flask import Flask, jsonify

app = Flask(__name__)

all_records = [
    {
        "name": "Radiohead",
        "albums": [
            {
                "title": "The King of Limbs",
                "description": "An experimental rock album."
            },
            {
                "title": "OK Computer",
                "description": "An alternative rock album."
            }
        ]
    },
    {
        "name": "Portishead",
        "albums": [
            {
                "title": "Dummy",
                "description": "A trip-hop album."
            },
            {
                "title": "Third",
                "description": "An experimental music album."
            }
        ]
    }
]

@app.route('/')
def hello():
    return '<h1>Hello World!</h1>'

@app.route('/records/')
def get_records():
    return jsonify(all_records)

@app.route('/records/all_bands/')
def get_bands():
    return jsonify([band['name'] for band in all_records])

@app.route('/records/albums_by_band/<bandname>/')
def get_albums_by_band(bandname):
    for band in all_records:
        if band['name'].lower() == bandname.lower():
            return jsonify([album['title'] for album in band['albums']])
    return jsonify({"message": "Band not found"}), 404

@app.route('/records/all_albums/')
def get_all_albums():
    albums = [
        album['title']
        for band in all_records
        for album in band['albums']
    ]
    return jsonify(albums)

@app.route('/records/<bandname>/<albumname>/')
def get_album_description(bandname, albumname):
    for band in all_records:
        if band['name'].lower() == bandname.lower():
            for album in band['albums']:
                if album['title'].lower() == albumname.lower():
                    return jsonify({"description": album['description']})
            return jsonify({"message": "Album not found"}), 404
    return jsonify({"message": "Band not found"}), 404

@app.route('/records/search/<keyword>/')
def search_albums(keyword):
    results = []
    for band in all_records:
        for album in band['albums']:
            if keyword.lower() in album['title'].lower():
                results.append({
                    "band": band['name'],
                    "album": album['title']
                })
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

