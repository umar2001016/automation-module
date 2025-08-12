import os
import pandas as pd
import google.generativeai as genai
from datetime import datetime

# ========== CONFIGURATION ==========
EXCEL_FILE = "Twitter_Trends_Filtered.xlsx"  # Path to your Excel file
API_KEY = "AIzaSyBo5zq-v5AZ9RZEBH1NVSuEzEu6-wqTs_w"      # Replace with your Gemini API key
OUTPUT_FOLDER = "blogs"              # Folder to store HTML files
# ===================================

# Ask for confirmation before running
start = input("Do you want to start generating blogs? (yes/no): ").strip().lower()
if start != "yes":
    print("Process canceled.")
    exit()

# Create output folder if not exists
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Configure Gemini API
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")  # Faster, cheaperemini-pro")

# Read Excel file
df = pd.read_excel(EXCEL_FILE)
print(df.columns)
print(df.head())

# Remove duplicates
df = df.drop_duplicates(subset=["TrendName"], keep="first")

for topic in df["TrendName"]:
    safe_filename = "".join(c if c.isalnum() else "_" for c in topic)[:50]
    file_path = os.path.join(OUTPUT_FOLDER, f"{safe_filename}.html")

    if os.path.exists(file_path):
        print(f"Skipping '{topic}' (already exists).")
        continue

    print(f"Generating blog for: {topic}")

    # Generate blog content
    prompt = f"""
    Write a detailed, SEO-friendly blog article about: "{topic}".
    Include headings, subheadings, and key points.
    Make it engaging, well-structured, and suitable for a tech audience.
    """
    response = model.generate_content(prompt)
    blog_content = response.text

    # HTML template
    html_code = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{topic}</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 40px;
                background-color: #f9f9f9;
                color: #333;
                line-height: 1.6;
            }}
            h1, h2, h3 {{
                color: #2c3e50;
            }}
            .container {{
                max-width: 800px;
                margin: auto;
                background: white;
                padding: 20px;
                border-radius: 8px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>{topic}</h1>
            {blog_content}
            <p><em>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</em></p>
        </div>
    </body>
    </html>
    """

    # Save HTML file
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html_code)

    print(f"✅ Blog saved: {file_path}")

print("🎯 All blogs generated successfully.")
