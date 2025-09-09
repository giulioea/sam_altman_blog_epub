import os
import requests
from bs4 import BeautifulSoup
import html2text

# URL of the RSS feed
ARCHIVE_URL = 'https://blog.samaltman.com/posts.atom'

# Directory to save posts
POSTS_DIR = 'posts'

# Create posts directory if it doesn't exist
if not os.path.exists(POSTS_DIR):
    os.makedirs(POSTS_DIR)

def fetch_page(url):
    """Fetch the content of a URL."""
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def parse_archive(xml):
    """Parse the RSS feed to extract post links, titles, and dates."""
    soup = BeautifulSoup(xml, 'xml')
    posts = []

    entries = soup.find_all('entry')

    for entry in entries:
        title = entry.find('title').text.strip()
        link_element = entry.find('link')
        url = link_element['href'] if link_element else ''
        published = entry.find('published').text.strip() if entry.find('published') else 'Unknown'
        # Parse date, e.g., 2023-01-01T00:00:00Z to 2023-01-01
        date = published.split('T')[0] if 'T' in published else published
        posts.append({
            'url': url,
            'title': title,
            'date': date
        })

    return posts

def download_post(post):
    """Download and save a single post."""
    html = fetch_page(post['url'])
    soup = BeautifulSoup(html, 'html.parser')

    # Extract the main content, assuming it's in a div with class 'post-content' or similar
    content_div = soup.find('div', class_='post-content') or soup.find('article')
    if not content_div:
        content_div = soup  # Fallback to whole page

    # Convert HTML to Markdown for structured saving
    h = html2text.HTML2Text()
    h.ignore_links = False
    markdown_content = h.handle(str(content_div))

    # Create filename from title
    filename = f"{post['date']}_{post['title'].replace(' ', '_').replace('/', '_')}.md"
    filepath = os.path.join(POSTS_DIR, filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"# {post['title']}\n\n")
        f.write(f"**Date:** {post['date']}\n\n")
        f.write(f"**URL:** {post['url']}\n\n")
        f.write(markdown_content)

    print(f"Saved: {filepath}")

def main():
    
    page_numbers = [1,2,3,4,5]    
    
    for page_index in page_numbers:
        print("Fetching archive page...")
        archive_html = fetch_page(ARCHIVE_URL+'?page='+str(page_index))
        print('archive source download:'+ARCHIVE_URL+'?page='+str(page_index))

        print("Parsing archive...")
        posts = parse_archive(archive_html)
        
        print(f"Found {len(posts)} posts.")
        for post in posts:
            print(f"Downloading: {post['title']}")
            try:
                download_post(post)
            except Exception as e:
                print(f"Error downloading {post['title']}: {e}")

if __name__ == '__main__':
    main()
