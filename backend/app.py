from flask import Flask, jsonify, request
from flask_cors import CORS
import feedparser
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
CORS(app)

# Gemini API設定
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))
model = genai.GenerativeModel('gemini-pro')

# RSS URL設定
RSS_URLS = {
    'business': 'https://news.yahoo.co.jp/rss/categories/business.xml',
    'sports': 'https://news.yahoo.co.jp/rss/categories/sports.xml',
    'entertainment': 'https://news.yahoo.co.jp/rss/categories/entertainment.xml'
}

@app.route('/api/news/<category>', methods=['GET'])
def get_news(category):
    if category not in RSS_URLS:
        return jsonify({'error': 'Invalid category'}), 400
    
    # RSSフィード取得
    feed = feedparser.parse(RSS_URLS[category])
    news_items = []
    
    # 最大10件取得
    for entry in feed.entries[:10]:
        # Geminiでタグ生成
        prompt = f"""
        以下のニュース記事のタイトルから、適切な3つのタグをカンマ区切りで生成してください。
        タイトル: {entry.title}
        """
        
        response = model.generate_content(prompt)
        tags = response.text.strip()
        
        news_items.append({
            'title': entry.title,
            'link': entry.link,
            'published': entry.get('published', ''),
            'summary': entry.get('summary', ''),
            'tags': tags
        })
    
    return jsonify({'category': category, 'news': news_items})

if __name__ == '__main__':
    app.run(debug=True, port=5000)