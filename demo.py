from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import pandas as pd
import time

# === Category Keywords ===
categories = {
    "IT World": ["AI", "Machine Learning", "Cybersecurity", "Microsoft", "Google", "OpenAI", "Tech", "Apple"],
    "New Web Development Trends": ["React", "Node", "JavaScript", "CSS", "Next.js", "Frontend", "Backend", "Web3", "Tailwind", "HTML", "PHP"],
    "New in Corruption": ["politics", "scandal", "fraud", "corruption", "bribery", "crime", "embezzlement"]
}

# === Configure Headless Chrome ===
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run in background
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=chrome_options)

# === Open trends24.in ===
driver.get("https://trends24.in/")
time.sleep(3)  # Wait for JS to load

html = driver.page_source
driver.quit()

# === Parse HTML ===
soup = BeautifulSoup(html, 'html.parser')

# Get all trend names
trends = [trend.get_text(strip=True) for trend in soup.select('.trend-card__list a')]

# === Filter, Categorize, and Remove Duplicates ===
seen = set()
filtered_data = []
for trend in trends:
    for category, keywords in categories.items():
        if any(keyword.lower() in trend.lower() for keyword in keywords):
            if trend not in seen:
                seen.add(trend)
                filtered_data.append({"Trend Name": trend, "Category": category})
            break  # stop checking once matched

# === Save to Excel ===
if filtered_data:
    df = pd.DataFrame(filtered_data)
    df.to_excel("Twitter_Trends_Filtered.xlsx", index=False)
    print("✅ Filtered trending topics saved to Twitter_Trends_Filtered.xlsx")
else:
    print("⚠ No matching trends found for the specified categories.")
