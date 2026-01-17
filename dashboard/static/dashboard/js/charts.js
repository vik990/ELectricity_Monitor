const ctx = document.getElementById('energyUsageChart').getContext('2d');

const energyUsageChart = new Chart(ctx, {
    type: 'line',
    data: {
        labels: [], // Populate with dates or time intervals
        datasets: [{
            label: 'Energy Usage (kWh)',
            data: [], // Populate with energy usage data
            borderColor: 'rgba(75, 192, 192, 1)',
            backgroundColor: 'rgba(75, 192, 192, 0.2)',
            borderWidth: 1,
            fill: true,
        }]
    },
    options: {
        responsive: true,
        scales: {
            y: {
                beginAtZero: true,
                title: {
                    display: true,
                    text: 'Energy Usage (kWh)'
                }
            },
            x: {
                title: {
                    display: true,
                    text: 'Date'
                }
            }
        },
        plugins: {
            legend: {
                display: true,
                position: 'top',
            },
            tooltip: {
                mode: 'index',
                intersect: false,
            }
        }
    }
});

// Function to update chart data
function updateChartData(labels, data) {
    energyUsageChart.data.labels = labels;
    energyUsageChart.data.datasets[0].data = data;
    energyUsageChart.update();
}