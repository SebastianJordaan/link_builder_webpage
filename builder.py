import json

# Load JSON data from a file
with open('links.json', 'r') as file:
    data = json.load(file)

# Start building the HTML content
html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Link Directory</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h2 { color: #2c3e50; }
        ul { list-style-type: none; padding-left: 0; }
        li { margin-bottom: 5px; }
        a { text-decoration: none; color: #2980b9; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
"""

# Add headings and links
for section in data:
    html_content += f"<h2>{section['heading']}</h2>\n<ul>\n"
    for link in section['links']:
        html_content += f"  <li><a href=\"{link['link_value']}\" target=\"_blank\">{link['link_name']}</a></li>\n"
    html_content += "</ul>\n"

# Close HTML tags
html_content += """
</body>
</html>
"""

# Write the HTML content to a file
with open('output.html', 'w') as html_file:
    html_file.write(html_content)

print("HTML page generated successfully as 'output.html'")
