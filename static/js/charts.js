function renderCharts(analytics) {
  const pieCtx = document.getElementById('pieChart').getContext('2d');
  const barCtx = document.getElementById('barChart').getContext('2d');

  new Chart(pieCtx, {
    type: 'pie',
    data: {
      labels: ['Normal', 'Attack'],
      datasets: [{
        data: [analytics.normal, analytics.attack],
        backgroundColor: ['#1f8efa', '#ff5c7c'],
        borderColor: ['#ffffff', '#ffffff'],
        borderWidth: 1
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: {
          position: 'bottom',
          labels: { color: '#ffffff' }
        }
      }
    }
  });

  new Chart(barCtx, {
    type: 'bar',
    data: {
      labels: ['Normal', 'Attack'],
      datasets: [{
        label: 'Prediction Counts',
        data: [analytics.normal, analytics.attack],
        backgroundColor: ['#1f8efa', '#ff5c7c']
      }]
    },
    options: {
      responsive: true,
      scales: {
        x: { ticks: { color: '#ffffff' } },
        y: { ticks: { color: '#ffffff' } }
      },
      plugins: {
        legend: { display: false }
      }
    }
  });
}
