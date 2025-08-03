import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.themoviedb.org/movie"

header = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
    'Chrome/79.0.3945.117 Safari/537.36'}

r = requests.get(url, headers=header).text
soup = BeautifulSoup(r, 'lxml')

base_URL = "https://www.themoviedb.org"

load_more = "https://www.themoviedb.org/movie?page="

list_of_pages = []
for p in range(1, 51):
    list_of_pages.append(load_more+str(p))


count = 30
all_movies_lst = []
current_pro = ''

for val in list_of_pages[5:]:
    print(val)
    html_content = requests.get(val, headers=header).text
    soup = BeautifulSoup(html_content, 'lxml')
    section = soup.find('section', class_='panel results')
    all_movies_div = section.find_all('div', class_="card style_1")

    for i in all_movies_div[:count]:
        content_div = i.find('div', class_='content')
        movie_name = content_div.find('a').text
        release_date = content_div.find('p')
        rating_div = i.find('div', class_="outer_ring")
        rating_tag = rating_div.find('div')
        ratings = rating_tag['data-percent']
        base_URL = "https://www.themoviedb.org"
        movie_url = content_div.find('a')['href']
        URL = base_URL+movie_url

        movie_info = requests.get(URL, headers=header).text
        movie_info_soup = BeautifulSoup(movie_info, 'lxml')
        genres_info = movie_info_soup.find('span', class_="genres")
        genres = genres_info.find_all('a')
        genres_lst = []
        for items in genres:
            genres_lst.append(items.text)
        Genres = ",".join(genres_lst)
        if Genres == '':
            Genres = "None"
        runtime_info = movie_info_soup.find('span', class_="runtime")
        if runtime_info == None:
            runtime = "Not defined"
        else:
            runtime = runtime_info.text.strip()
        director_info = movie_info_soup.find_all('li', class_="profile")
        for items in director_info:
            li_role = items.find("p", class_="character")
            current_pro = items.find('a').text
            if "Director" in li_role.text:
                break

        all_movies_dict = {
            'Name': movie_name.lstrip(),
            'Rating': ratings,
            'Genre': Genres,
            'Release Date': release_date.text,
            'Runtime': runtime,
            'Director': current_pro,
            'Url': URL
        }

        all_movies_lst.append(all_movies_dict)

df = pd.DataFrame(all_movies_lst)
#print(df)

df.to_excel("Movies_data0.xlsx")
df = pd.read_excel('Movies_data0.xlsx')
print(df.isnull().sum())
print("Done")