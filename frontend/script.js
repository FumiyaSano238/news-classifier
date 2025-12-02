const API_BASE_URL = 'http://localhost:5000/api';

async function loadNews(category) {
    const loading = document.getElementById('loading');
    const newsContainer = document.getElementById('news-container');
    
    // ローディング表示
    loading.style.display = 'block';
    newsContainer.innerHTML = '';
    
    try {
        const response = await fetch(`${API_BASE_URL}/news/${category}`);
        const data = await response.json();
        
        // ニュース表示
        displayNews(data.news);
    } catch (error) {
        console.error('Error:', error);
        newsContainer.innerHTML = '<p class="error">ニュースの取得に失敗しました</p>';
    } finally {
        loading.style.display = 'none';
    }
}

function displayNews(newsItems) {
    const newsContainer = document.getElementById('news-container');
    
    newsItems.forEach(item => {
        const newsCard = document.createElement('div');
        newsCard.className = 'news-card';
        
        newsCard.innerHTML = `
            <h3><a href="${item.link}" target="_blank">${item.title}</a></h3>
            <p class="date">${item.published}</p>
            <p class="summary">${item.summary}</p>
            <div class="tags">
                ${item.tags.split(',').map(tag => 
                    `<span class="tag">${tag.trim()}</span>`
                ).join('')}
            </div>
        `;
        
        newsContainer.appendChild(newsCard);
    });
}

// 初期表示
window.onload = () => {
    loadNews('business');
};