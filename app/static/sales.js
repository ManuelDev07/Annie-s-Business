document.addEventListener('DOMContentLoaded', function () {
    // Base Data
    const productsData = window.salesData.topProducts;
    const brandsData = window.salesData.topBrands;

    // Products Chart Config
    const ctxProducts = document.getElementById('productsChart');
    if (ctxProducts && productsData.length > 0) {
        new Chart(ctxProducts, {
            type: 'bar',
            data: {
                labels: productsData.map(p => p.name),
                datasets: [{
                    label: 'Rentabilidad ($)',
                    data: productsData.map(p => p.profitability),
                    backgroundColor: 'rgba(75, 192, 192, 0.6)',
                    borderColor: 'rgba(75, 192, 192, 1)',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                indexAxis: 'y',
                plugins: {
                    tooltip: {
                        callbacks: {
                            afterLabel: function (context) {
                                const margin = productsData[context.dataIndex].margin;
                                return 'Margen: ' + margin + '%';
                            }
                        }
                    }
                }
            }
        });
    }

    // Brands Chart Config
    const ctxBrands = document.getElementById('brandsChart');
    if (ctxBrands && brandsData.length > 0) {
        new Chart(ctxBrands, {
            type: 'bar',
            data: {
                labels: brandsData.map(b => b.name),
                datasets: [{
                    label: 'Rentabilidad ($)',
                    data: brandsData.map(b => b.profitability),
                    backgroundColor: 'rgba(153, 102, 255, 0.6)',
                    borderColor: 'rgba(153, 102, 255, 1)',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                indexAxis: 'y',
                plugins: {
                    tooltip: {
                        callbacks: {
                            afterLabel: function (context) {
                                const margin = brandsData[context.dataIndex].margin;
                                return 'Margen: ' + margin + '%';
                            }
                        }
                    }
                }
            }
        });
    }
});
