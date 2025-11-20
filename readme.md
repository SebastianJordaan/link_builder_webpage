# Link Directory Generator 🗂️

This Python script reads a structured JSON file containing categorized web links and generates a responsive HTML page that displays them in a clean, organized layout.

## Features

- ✅ Converts JSON data into a visually styled HTML page
- 📦 Displays headings and their associated links
- 🧱 Arranges headings in rows of 6 boxes per row
- 🕳️ Supports empty "blank" headings as placeholders
- 🔗 Clickable links open in new tabs

## JSON Format

The input JSON file should be an array of objects with the following structure:

```json
[
  {
    "heading": "Category Name",
    "links": [
      {
        "link_name": "Example Site",
        "link_value": "https://www.example.com"
      }
    ]
  },
  {
    "heading": "blank",
    "links": []
  }
]
