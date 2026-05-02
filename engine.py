from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time, random

def scrape_movies(pages=5):
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("user-agent=Mozilla/5.0")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    base_url = "https://www.imdb.com/search/title/?title_type=feature&release_date=2024-01-01,2024-12-31"
    data = []

    try:
        for page in range(pages):
            url = base_url + f"&start={page*50}"
            print(f"Scraping Page {page+1}")

            driver.get(url)
            time.sleep(random.uniform(3, 5))

            movies = driver.find_elements(By.CSS_SELECTOR, 'li.ipc-metadata-list-summary-item')

            for movie in movies:
                try:
                    name = movie.find_element(By.CSS_SELECTOR, 'h3').text

                    try:
                        story = movie.find_element(By.CSS_SELECTOR, '.ipc-html-content-inner-div').text
                    except:
                        story = "No Storyline Available"

                    data.append({
                        "Movie Name": name,
                        "Storyline": story
                    })

                except:
                    continue

        df = pd.DataFrame(data)
        df.to_csv("data/movies.csv", index=False)
        print("✅ Scraping completed!")

    finally:
        driver.quit()

if __name__ == "__main__":
    scrape_movies(pages=10)