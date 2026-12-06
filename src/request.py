import requests
from io import BytesIO
from PIL import Image, ImageTk

QUERY = '''
query ($search: String) {
  Media(search: $search, type: ANIME) {
    id
    title { romaji english native }
    coverImage { large }
    averageScore
    genres
    tags {name rank}
    episodes
    status
    description
  }
}
'''

def search_anime(name):
    response = requests.post(
        'https://graphql.anilist.co',
        json={'query': QUERY, 'variables': {'search': name}},
        timeout=10,
    )
    data = response.json()
    if 'errors' in data:
        return None
    return data['data']['Media']

def load_image(url, size=(200, 300)):
    content = requests.get(url, timeout=10).content
    img = Image.open(BytesIO(content)).resize(size)
    return ImageTk.PhotoImage(img)
