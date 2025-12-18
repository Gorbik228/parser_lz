from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import csv
import time

options = Options()
driver = webdriver.Chrome(options=options)
driver.get('https://www.imdb.com/chart/top/?ref_=nv_mv_250')

time.sleep(6)

start = time.time()
movie_items = driver.find_elements(By.XPATH, '//div[contains(@class,"ipc-metadata-list-summary-item")]')

movies_names = []
years = []
durations = []
ages = []

for item in movie_items:
    movies = item.find_element(By.XPATH, './/h3').text.strip()
    movies_names.append(movies)

    year = item.find_element(By.XPATH, './/span[contains(@class,"cli-title-metadata-item")][1]').text.strip()
    years.append(year)

    duration = item.find_element(By.XPATH, './/span[contains(@class,"cli-title-metadata-item")][2]').text.strip()
    durations.append(duration)

    try:
        age = item.find_element(By.XPATH, './/span[contains(@class,"cli-title-metadata-item")][3]').text.strip()
        ages.append(age)
        
    except:
        ages.append("Неизвестно")

end = time.time()
all_time = end - start

list = []
seen_movies = set()

for movies, year, duration, age in zip(movies_names, years, durations, ages):
    if movies in seen_movies:
        continue
    seen_movies.add(movies)

    year_clean = ''.join(ch for ch in year if ch.isdigit())
    if not year_clean or len(year_clean) != 4:
        year_clean = "Неизвестно"


    age_clean = age.strip()
    if age_clean == "" or age_clean.lower() in ["n/a", "none"]:
        age_clean = "Неизвестно"

    list.append((movies, year_clean, duration, age_clean))

with open('top_250_movies_clean.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Название фильма', 'Год выпуска', 'Продолжительность', 'Возрастное ограничение'])
    writer.writerows(list)

with open('time_work.csv', 'w', newline='', encoding='utf-8') as file2:
    writer2 = csv.writer(file2)
    writer2.writerow(['Функция', 'Время выполнения'])
    writer2.writerow(['Сбор и обработка данных', all_time])

driver.quit()
