document.addEventListener('DOMContentLoaded', () => {
    const trendsBody = document.getElementById('trends-body');
    const lastUpdated = document.getElementById('last-updated');
    let sentimentChart;

    async function fetchTrends() {
        try {
            const response = await fetch('/api/trends');
            const data = await response.json();
            updateUI(data);
        } catch (error) {
            console.error('Error fetching trends:', error);
        }
    }

    function updateUI(data) {
        // Update Table
        trendsBody.innerHTML = '';
        data.forEach(coin => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td><strong>${coin.name}</strong></td>
                <td>${coin.price}</td>
                <td style="color: ${parseFloat(coin.change) >= 0 ? 'var(--success)' : 'var(--danger)'}">${coin.change}</td>
                <td><span class="sentiment-pill ${coin.sentiment}">${coin.sentiment}</span></td>
                <td><span class="prediction">${coin.prediction}</span></td>
                <td class="ai-insight"><em>${coin.ai_insight}</em></td>
            `;
            trendsBody.appendChild(row);
        });

        // Update Overview Cards
        const topCoin = data.reduce((prev, current) => (prev.sentiment_score > current.sentiment_score) ? prev : current);
        document.getElementById('top-sentiment').querySelector('.value').innerText = topCoin.name;
        
        const avgSentiment = data.reduce((acc, current) => acc + current.sentiment_score, 0) / data.length;
        let mood = "Neutral";
        if (avgSentiment > 0.1) mood = "Bullish 🔥";
        if (avgSentiment < -0.1) mood = "Fearful 📉";
        document.getElementById('market-mood').querySelector('.value').innerText = mood;

        // Update Chart
        updateChart(data);

        // Update Timestamp
        const now = new Date();
        lastUpdated.innerText = `Last update: ${now.toLocaleTimeString()}`;
    }

    function updateChart(data) {
        const ctx = document.getElementById('sentimentChart').getContext('2d');
        const labels = data.map(c => c.name);
        const scores = data.map(c => c.sentiment_score);

        if (sentimentChart) {
            sentimentChart.destroy();
        }

        sentimentChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Sentiment Score',
                    data: scores,
                    backgroundColor: scores.map(s => s >= 0 ? 'rgba(0, 242, 255, 0.5)' : 'rgba(255, 0, 85, 0.5)'),
                    borderColor: scores.map(s => s >= 0 ? '#00f2ff' : '#ff0055'),
                    borderWidth: 2,
                    borderRadius: 10
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: {
                        beginAtZero: true,
                        grid: { color: 'rgba(255,255,255,0.05)' }
                    },
                    x: {
                        grid: { display: false }
                    }
                },
                plugins: {
                    legend: { display: false }
                }
            }
        });
    }

    // Initial fetch and interval
    fetchTrends();
    setInterval(fetchTrends, 30000); // Update every 30 seconds
});
