from flask import Flask, jsonify, render_template
import xml.etree.ElementTree as ET
import urllib.request
import re
import os

app = Flask(__name__)

def fetch_and_parse_feed():
    url = "https://docs.cloud.google.com/feeds/bigquery-release-notes.xml"
    req = urllib.request.Request(
        url, 
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    )
    with urllib.request.urlopen(req, timeout=10) as response:
        xml_data = response.read()
    
    root = ET.fromstring(xml_data)
    namespace = {'atom': 'http://www.w3.org/2005/Atom'}
    
    entries = []
    for entry in root.findall('atom:entry', namespace):
        title = entry.find('atom:title', namespace).text
        updated_elem = entry.find('atom:updated', namespace)
        updated = updated_elem.text if updated_elem is not None else ""
        link_elem = entry.find('atom:link', namespace)
        link = link_elem.attrib.get('href', '') if link_elem is not None else ""
        content_elem = entry.find('atom:content', namespace)
        content_html = content_elem.text if content_elem is not None else ""
        
        # Parse the HTML content to extract individual updates
        items = []
        # Split by h3 tag while capturing the header type
        parts = re.split(r'<h3>(.*?)</h3>', content_html)
        if len(parts) > 1:
            for i in range(1, len(parts), 2):
                if i + 1 < len(parts):
                    update_type = parts[i].strip()
                    update_html = parts[i+1].strip()
                    # Strip tags to get clean plain text for tweets
                    plain_text = re.sub(r'<[^>]+>', '', update_html)
                    plain_text = re.sub(r'\s+', ' ', plain_text).strip()
                    
                    items.append({
                        'type': update_type,
                        'html': update_html,
                        'plain_text': plain_text
                    })
        else:
            plain_text = re.sub(r'<[^>]+>', '', content_html)
            plain_text = re.sub(r'\s+', ' ', plain_text).strip()
            items.append({
                'type': 'General',
                'html': content_html,
                'plain_text': plain_text
            })
            
        entries.append({
            'date': title,
            'updated': updated,
            'link': link,
            'items': items
        })
        
    return entries

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/releases')
def get_releases():
    try:
        releases = fetch_and_parse_feed()
        return jsonify({'status': 'success', 'data': releases})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
