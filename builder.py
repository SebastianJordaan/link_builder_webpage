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
        .row { display: flex; flex-wrap: wrap; margin-bottom: 20px; }
        .heading-box {
            flex: 1 0 16%; /* roughly 6 per row */
            box-sizing: border-box;
            padding: 10px;
            margin: 5px;
            border: 1px solid #ccc;
            min-height: 100px;
        }
        .heading-box h3 {
            margin-top: 0;
            color: #2c3e50;
        }
        .heading-box ul {
            list-style-type: none;
            padding-left: 0;
        }
        .heading-box li {
            margin-bottom: 5px;
        }
        .heading-box a {
            text-decoration: none;
            color: #2980b9;
        }
        .heading-box a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
<div class="container">
"""

# Add headings and links in rows of 6
for i, section in enumerate(data):
    if i % 6 == 0:
        html_content += '<div class="row">\n'

    html_content += '<div class="heading-box">\n'
    if section['heading'].lower() != "blank":
        html_content += f"<h3>{section['heading']}</h3>\n<ul>\n"
        for link in section['links']:
            html_content += f"  <li><a href=\"{link['link_value']}\" target=\"_blank\">{link['link_name']}</a></li>\n"
        html_content += "</ul>\n"
    html_content += "</div>\n"

    if (i + 1) % 6 == 0 or i == len(data) - 1:
        html_content += '</div>\n'

# Close HTML tags
html_content += """
</div>
</body>
</html>
"""

# Write the HTML content to a file
with open('output.html', 'w') as html_file:
    html_file.write(html_content)

print("HTML page generated successfully as 'output.html'")
