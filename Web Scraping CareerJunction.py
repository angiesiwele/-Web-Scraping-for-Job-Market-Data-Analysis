import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. User Interaction
search_term = input("Enter the job title you want to search for: ").strip()
formatted_term = search_term.replace(" ", "%20")

# Corrected URL format
url = f"https://www.careerjunction.co.za/jobs/results?keywords={formatted_term}"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/115.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
    "Connection": "keep-alive",
}


print(f"Requesting URL: {url}")
response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # Updated selector based on actual site structure
    job_cards = soup.find_all('div', class_="module job-result")

    titles, recruiters, salaries, positions, locations, dates = [], [], [], [], [], []

    for card in job_cards:
        # Safely extract each element, fallback to "N/A" if missing
        title = card.find('h2')
        titles.append(title.text.strip() if title else "N/A")

        recruiter = card.find('h3')
        recruiters.append(recruiter.text.strip() if recruiter else "N/A")

        salary = card.find('li', class_="salary")
        salaries.append(salary.text.strip() if salary else "N/A")

        position = card.find('li', class_="position")
        positions.append(position.text.strip() if position else "N/A")

        location = card.find('li', class_="location")
        locations.append(location.text.strip() if location else "N/A")

        date_posted = card.find('li', class_="updated-time")
        dates.append(date_posted.text.strip() if date_posted else "N/A")

    print(f"Found {len(titles)} job listings. Preparing to save...")

    data = {
        "Title": titles,
        "Recruiter": recruiters,
        "Salary": salaries,
        "Position": positions,
        "Location": locations,
        "Date Posted": dates
    }

    df = pd.DataFrame(data)

    # Safe filename
    safe_search_term = search_term.lower().replace(" ", "_")
    csv_filename = f"{safe_search_term}_job_results.csv"
    df.to_csv(csv_filename, index=False)

    print(f"Job results saved to {csv_filename}")

else:
    print(f"Failed to retrieve data. Status Code: {response.status_code}")
