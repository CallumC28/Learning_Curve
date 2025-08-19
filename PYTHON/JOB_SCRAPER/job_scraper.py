import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

def get_job_listings(query, location, num_pages=1):
    base_url = "https://uk.indeed.com/jobs"
    all_jobs = []

    for page in range(num_pages):
        params = {
            "q": query,
            "l": location,
            "start": page * 10
        }
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        response = requests.get(base_url, params=params, headers=headers)
        print("Requested URL:", response.url)  # Print requested URL for debugging
        print("Response status code:", response.status_code)  # Print response status code for debugging

        if response.status_code != 200:
            print("Failed to fetch the page")
            continue

        soup = BeautifulSoup(response.text, 'html.parser')

        job_cards = soup.find_all('div', class_='jobsearch-SerpJobCard')

        for job in job_cards:
            job_title = job.find('a', class_='jobtitle')['title'].strip()  # Extract job title from link title attribute
            print("Job Title:", job_title)  # Print job title for debugging
            print("Query Term:", query)  # Print query term for debugging

            if query.strip().lower() in job_title.strip().lower():  # Check if query term is in the job title
                job_link = urljoin(base_url, job.find('a', class_='jobtitle')['href'])
                company = job.find('span', class_='company').text.strip()
                location = job.find('div', class_='location').text.strip() if job.find('div', class_='location') else "N/A"
                summary = job.find('div', class_='summary').text.strip()

                all_jobs.append({
                    "Title": job_title,
                    "Company": company,
                    "Location": location,
                    "Summary": summary,
                    "Link": job_link
                })

    return all_jobs

def save_to_csv(jobs, filename="job_listings.csv"):
    df = pd.DataFrame(jobs)
    df.to_csv(filename, index=False)

if __name__ == "__main__":
    job_query = input("Enter the job title: ")
    job_location = input("Enter the job location: ")
    pages = int(input("Enter the number of pages to scrape: "))

    jobs = get_job_listings(job_query, job_location, pages)
    save_to_csv(jobs)

    print(f"Scraped {len(jobs)} job listings.")
    print(f"Saved to job_listings.csv")
