from flask import Flask, request, jsonify, Response
##from flask_api import status
import json

app = Flask(__name__)

def validate_schema(data):
    """
    Validate that the JSON schema has at least one heading.
    Links are optional.
    """
    if not isinstance(data, list):
        return False, "Root must be a JSON array."

    if len(data) == 0:
        return False, "At least one heading is required."

    for section in data:
        if "heading" not in section:
            return False, "Each object must contain a 'heading'."
        if not isinstance(section["heading"], str):
            return False, "'heading' must be a string."
        if "links" in section:
            if not isinstance(section["links"], list):
                return False, "'links' must be an array if provided."
            for link in section["links"]:
                if not isinstance(link, dict):
                    return False, "Each link must be an object."
                if "link_name" not in link or "link_value" not in link:
                    return False, "Each link must contain 'link_name' and 'link_value'."
    return True, None


def generate_html(data):
    """
    Generate HTML content from the validated JSON data.
    """
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Link Directory</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            .row { display: flex; flex-wrap: wrap; margin-bottom: 20px; }
            .heading-box {
                flex: 1 0 16%;
                box-sizing: border-box;
                padding: 10px;
                margin: 5px;
                border: 1px solid #ccc;
                min-height: 100px;
            }
            .heading-box h3 { margin-top: 0; color: #2c3e50; }
            .heading-box ul { list-style-type: none; padding-left: 0; }
            .heading-box li { margin-bottom: 5px; }
            .heading-box a { text-decoration: none; color: #2980b9; }
            .heading-box a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
    <div class="container">
    """

    for i, section in enumerate(data):
        if i % 6 == 0:
            html_content += '<div class="row">\n'

        html_content += '<div class="heading-box">\n'
        if section["heading"].lower() != "blank":
            html_content += f"<h3>{section['heading']}</h3>\n<ul>\n"
            if "links" in section:
                for link in section["links"]:
                    html_content += f"  <li><a href=\"{link['link_value']}\" target=\"_blank\">{link['link_name']}</a></li>\n"
            html_content += "</ul>\n"
        html_content += "</div>\n"

        if (i + 1) % 6 == 0 or i == len(data) - 1:
            html_content += '</div>\n'

    html_content += """
    </div>
    </body>
    </html>
    """
    return html_content


@app.route('/generatehtml', methods=['POST'])
def generate():
    try:
        data = request.get_json()
    except Exception:
        return jsonify({"error": "Invalid JSON"})##, status.HTTP_400_BAD_REQUEST

    valid, error = validate_schema(data)
    if not valid:
        return jsonify({"error": error})##, status.HTTP_400_BAD_REQUEST

    html_output = generate_html(data)
    return Response(html_output, mimetype='text/html')


if __name__ == '__main__':
    # app.run(debug=True)
    app.run(host='0.0.0.0', port=5000, debug=True) # Enable debug mode for development
