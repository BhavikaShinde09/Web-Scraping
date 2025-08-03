# import requests
# from bs4 import BeautifulSoup
# import pandas  

# url = 'https://github.com/topics/data-visualization'
# r = requests.get(url)
# htmlContent = r.content
# #print(htmlContent)

# soup = BeautifulSoup(htmlContent, 'html.parser')
# print(soup.prettify)

# div_tag = soup.find('div',class_= 'd-sm-flex')
# #print(div_tag)

# Repositary_Name = soup.find('a',class_="text-bold wb-break-word")
# #print(Repositary_Name)

# Username = div_tag.find('a').text
# #print(Username)

# Stars = soup.find('span',id="repo-stars-counter-star") 
# #print(Stars.text)

# URL_link = soup.find('a',class_="text-bold wb-break-word")['href']
# #print(URL_link)

# base_URL = 'https://github.com/'+URL_link
# #print(base_URL)

# first_div = soup.find_all('div', class_='d-flex flex-justify-between my-3')

# info_list = []
# for div_tag in first_div:
#     Repositary_Name = div_tag.find('a', class_="text-bold wb-break-word").text
#     Username = div_tag.a.text
#     Stars = div_tag.find('span',id="repo-stars-counter-star")['title']
#     URL_link = div_tag.find('a',class_="text-bold wb-break-word")['href']
#     Repo_URL =  base_URL+URL_link
#     DataVisual_dd = {
#         'Repository Name':Repositary_Name.strip(),
#         'Username':Username.strip(),
#         'Stars':Stars,
#         'URL':Repo_URL 
#     }
#     info_list.append(DataVisual_dd)
#     #print(DataVisual_dd)

import requests
import pandas as pd
from bs4 import BeautifulSoup
base_URL = "https://github.com/"
load_more = "https://github.com/topics/data-visualization?page="
page_list = []
for data in range(1,8):
    page_list.append(load_more+str(data))

count = 30
all_data_lst = []
for val in page_list:
    r = requests.get(val).text
    soup = BeautifulSoup(r,'html.parser')
    all_divs = soup.find_all('div',class_='d-flex flex-justify-between my-3')
    if(val == page_list[6]):
        count = 20
    for data in all_divs[:count]:
        Repositary_Name = data.find('a', class_="text-bold wb-break-word").text
        Username = data.a.text
        Stars = data.find('span',id="repo-stars-counter-star")['title']
        URL_link = data.find('a',class_="text-bold wb-break-word")['href']
        Repo_URL =  base_URL+URL_link
        
        all_data_dict = {
            'Repository Name':Repositary_Name.strip(),
            'Username':Username.strip(),
            'Stars':Stars,
            'URL':Repo_URL 
        }
 
        all_data_lst.append(all_data_dict)
        

df = pd.DataFrame(all_data_lst)
df.to_excel("DataVisualization_2.xlsx")
print("Done")