# Sam Altman Blog Posts to EPUB Converter

This project scrapes Sam Altman's blog posts from his RSS feed, converts them to Markdown files, and then compiles them into a single EPUB file for easy reading on e-readers.

Source: https://blog.samaltman.com/archive

## Project Overview

The project consists of two main components:
1. **Scraper** (`scraper.py`): Downloads blog posts from Sam Altman's website and saves them as Markdown files
2. **Converter**: Uses Pandoc to convert the Markdown files into an EPUB book

## Current Status

### Working Features
- **EPUB Generation**
- **Index for Every Blog Post**: Table of contents automatically generated with links to each post

### Possible Improvements
- **Include Images**: Fix malformed image URLs and download/embed images in EPUB
- **Ebook Thumbnail**: Add custom cover image/thumbnail for the EPUB file
- **Text format**: Minor things like "the header is written twice"

## Prerequisites

- **Python 3** with packages: `requests`, `beautifulsoup4`, `html2text`
- **Pandoc**: A universal document converter

Install dependencies:
```bash
pip install requests beautifulsoup4 html2text
sudo apt update && sudo apt install -y pandoc
```

## File Structure

- `scraper.py`: Python script to scrape and download blog posts
- `posts/`: Directory containing all downloaded Markdown blog posts
- `sam_altman_blog.epub`: Generated EPUB file

## Usage

### 1. Scrape Blog Posts

Run the scraper to download posts as Markdown files:
```bash
python scraper.py
```

**How scraper.py works:**
- Fetches the RSS feed from `https://blog.samaltman.com/posts.atom`
- Parses XML to extract post URLs, titles, and publication dates
- Downloads each post's HTML content
- Converts HTML to Markdown using `html2text`
- Saves files in `posts/` directory with format: `YYYY-MM-DD_Title.md`

### 2. Convert Markdown to EPUB

After scraping, convert the Markdown files to EPUB:
```bash
pandoc posts/*.md -o sam_altman_blog.epub --toc --toc-depth=1 --metadata title="Sam Altman Blog Posts"
```

### Pandoc Command Explanation:
- `posts/*.md`: Input all Markdown files from the posts directory
- `-o sam_altman_blog.epub`: Output filename
- `--toc`: Generate table of contents
- `--toc-depth=1`: Table of contents depth (chapters only)
- `--metadata title="..."`: Set EPUB title

## Features

- **Automated Scraping**: Downloads all available blog posts from RSS feed
- **Markdown Conversion**: Preserves formatting and structure from HTML
- **Table of Contents**: Automatically generated from post titles
- **Chronological Order**: Posts sorted by publication date
- **EPUB Format**: Compatible with all e-readers
- **Preserved Content**: Maintains original text and basic formatting

## Acknowledgments

Thanks to Sam Altman for maintaining his insightful blog and making the content publicly available.

**Note:** I tried to send a message to Sam Altman to notify him of this project, but I didn't find any way to send him a message. In case he wants this project to be removed for any reason, he can write me on LinkedIn: https://www.linkedin.com/in/giuliopeloso/ (I don't put here my email for spam reasons)

## Notes

- Some images may have malformed URLs and won't download, but text content is preserved
- Posts are saved with date and title in filename for easy organization
- The EPUB includes a table of contents for navigation
