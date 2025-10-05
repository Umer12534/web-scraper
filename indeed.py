import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://pk.indeed.com/jobs?q=&l=Lahore')

time.sleep(5)

# get job cards
job_cards = driver.find_elements(By.CLASS_NAME, 'job_seen_beacon')

data = []
for card in job_cards:
    try:
        job_title = card.find_element(By.CLASS_NAME, 'jobTitle').text
    except:
        job_title = "N/A"

    try:
        company_name = card.find_element(By.CSS_SELECTOR, 'span[data-testid="company-name"]').text
    except:
        company_name = "N/A"

    try:
        location = card.find_element(By.CSS_SELECTOR, 'div[data-testid="text-location"]').text
    except:
        location = "N/A"

    data.append([job_title, company_name, location])
    df = pd.DataFrame(data, columns=["Job Title", "Company Name", "Location"])
    df.to_csv("jobs.csv", index=False, encoding="utf-8")

    print("data is save jobs.csv")

    # print("-------------")
    # print(f"Job Title: {job_title}")
    # print(f"Company: {company_name}")
    # print(f"Location: {location}")
