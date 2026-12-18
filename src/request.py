import requests
from io import BytesIO
from PIL import Image, ImageTk

QUERY = '''
query ($search: String, $page: Int, $perPage: Int) {
    base: Media(search: $search, type: ANIME) {
        id
        title { romaji english native }
        coverImage { large }
        averageScore
        genres
        tags { name rank }
        episodes
        status
        popularity
        description
    }
    popular: Page(page: $page, perPage: $perPage) {
        media(type: ANIME, sort: POPULARITY_DESC) {
            id
            title { romaji english }
            popularity
            averageScore
            episodes
            seasonYear
        }
    }
}
'''

def search_anime(name):
    response = requests.post('https://graphql.anilist.co',json={'query': QUERY, 'variables': {'search': name}},timeout=10)
    data = response.json()
    if 'errors' in data:
        return None
    return data['data']['Media']

def load_image(url, size=(200, 300)):
    content = requests.get(url, timeout=10).content
    img = Image.open(BytesIO(content)).resize(size)
    return ImageTk.PhotoImage(img)

def pop_anime():
    
    response = requests.post(
        'https://graphql.anilist.co',
        json={'query': QUERY, 'variables': {'page': 1, 'perPage': 10}},
        timeout=10
    )
    response.raise_for_status()

    for anime in response.json()['data']['popular']['media']:
        title = anime['title']['english'] or anime['title']['romaji']
        print(f"{title} - popularity: {anime['popularity']}")