
from flask import Flask, jsonify, request
from urllib.parse import unquote

app = Flask(__name__)

# Sample music band dataset
all_records = [
    {
        "name": "Radiohead",
        "albums": [
            {
                "title": "OK Computer",
                "songs": [
                    "Airbag",
                    "Paranoid Android",
                    "Subterranean Homesick Alien"
                ]
            },
            {
                "title": "The Bends",
                "songs": [
                    "Planet Telex",
                    "The Bends"
                ]
            }
        ]
    },
    {
        "name": "Portishead",
        "albums": [
            {
                "title": "Dummy",
                "songs": [
                    "Mysterons",
                    "Sour Times"
                ]
            }
        ]
    }
]


# GET: Retrieve all bands
@app.route('/records/', methods=['GET'])
def get_all_records():
    return jsonify(all_records), 200


# GET: Retrieve one band's albums
@app.route('/records/<bandname>/albums/', methods=['GET'])
def get_albums(bandname):
    for band in all_records:
        if band['name'].lower() == bandname.lower():
            return jsonify(band['albums']), 200

    return jsonify({'error': 'Band name not found'}), 404


# POST: Create a new band
@app.route('/records/', methods=['POST'])
def create_a_record():

    if not request.is_json:
        return jsonify({'error': 'JSON data is required'}), 400

    data = request.get_json()

    if not data or not data.get('name'):
        return jsonify({
            'error': 'The new record needs a band name'
        }), 400

    new_record = {
        'name': data['name'],
        'albums': data.get('albums', [])
    }

    all_records.append(new_record)

    return jsonify({
        'message': 'Band created',
        'record': new_record,
        'url': '/records/{}/'.format(new_record['name'])
    }), 201


# POST: Add an album to an existing band
@app.route('/records/<bandname>/albums/', methods=['POST'])
def add_album(bandname):

    if not request.is_json:
        return jsonify({'error': 'JSON data is required'}), 400

    data = request.get_json()

    if not data or not data.get('title'):
        return jsonify({'error': 'Album title is required'}), 400

    for band in all_records:
        if band['name'].lower() == bandname.lower():

            new_album = {
                'title': data['title'],
                'songs': data.get('songs', [])
            }

            band['albums'].append(new_album)

            return jsonify({
                'message': 'Album created',
                'album': new_album
            }), 201

    return jsonify({'error': 'Band name not found'}), 404


# PUT: Update an existing band's name
@app.route('/records/<bandname>/', methods=['PUT'])
def update_band(bandname):

    if not request.is_json:
        return jsonify({'error': 'JSON data is required'}), 400

    data = request.get_json()

    if not data or not data.get('name'):
        return jsonify({
            'error': 'A new band name is required'
        }), 400

    for band in all_records:
        if band['name'].lower() == bandname.lower():

            old_name = band['name']
            band['name'] = data['name']

            return jsonify({
                'message': 'Band updated',
                'old_name': old_name,
                'new_record': band
            }), 200

    return jsonify({'error': 'Band name not found'}), 404


# DELETE: Delete an entire band
@app.route('/records/<bandname>/', methods=['DELETE'])
def delete_band(bandname):

    for band in all_records:
        if band['name'].lower() == bandname.lower():

            all_records.remove(band)

            return jsonify({
                'message': 'Band deleted successfully'
            }), 200

    return jsonify({'error': 'Band name not found'}), 404


# DELETE: Delete a song from an album
@app.route(
    '/records/<bandname>/<albumtitle>/<songtitle>/',
    methods=['DELETE']
)
def delete_song(bandname, albumtitle, songtitle):

    for band in all_records:

        if band['name'].lower() == unquote(bandname).lower():

            for album in band['albums']:

                if album['title'].lower() == unquote(albumtitle).lower():

                    if songtitle in album['songs']:

                        album['songs'].remove(songtitle)

                        return jsonify({
                            'message': 'Song deleted successfully',
                            'song': songtitle
                        }), 200

                    return jsonify({
                        'error': 'Song not found'
                    }), 404

            return jsonify({'error': 'Album not found'}), 404

    return jsonify({'error': 'Band name not found'}), 404


# GET: HATEOAS links
@app.route('/records/<bandname>/links/', methods=['GET'])
def get_band_links(bandname):

    for band in all_records:

        if band['name'].lower() == bandname.lower():

            return jsonify({
                'name': band['name'],
                'links': {
                    'self': '/records/{}/links/'.format(band['name']),
                    'albums': '/records/{}/albums/'.format(band['name']),
                    'delete': '/records/{}/'.format(band['name'])
                }
            }), 200

    return jsonify({'error': 'Band name not found'}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
