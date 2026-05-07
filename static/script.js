/**
 * TCP Advanced SmartGrid Monitor Core
 */

document.addEventListener('DOMContentLoaded', () => {
    const btnSim = document.getElementById('btnSim');
    const btnExport = document.getElementById('btnExport');
    const statusMsg = document.getElementById('statusMsg');
    const numInput = document.getElementById('numSessions');
    const eventFeed = document.getElementById('eventFeed');

    // Elements for metrics
    const normalCountEl = document.getElementById('normalCount');
    const abnormalCountEl = document.getElementById('abnormalCount');
    const totalCountEl = document.getElementById('totalCount');
    const healthIndexEl = document.getElementById('healthIndex');

    let summaryChart;
    let simulationData = [];

    const addFeedItem = (text, type = 'info') => {
        const time = new Date().toLocaleTimeString([], { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
        const item = document.createElement('div');
        item.className = `feed-item ${type === 'danger' ? 'danger' : ''}`;
        item.innerHTML = `[${time}] <span>DATA_LINK</span>: ${text}`;
        eventFeed.prepend(item);

        // Keep feed clean
        if (eventFeed.children.length > 20) eventFeed.lastChild.remove();
    };

    const updateMetrics = (data) => {
        normalCountEl.textContent = data.normal_count;
        abnormalCountEl.textContent = data.abnormal_count;
        totalCountEl.textContent = data.results.length;

        const health = Math.round((data.normal_count / data.results.length) * 100);
        healthIndexEl.textContent = `${health}%`;
        healthIndexEl.style.color = health > 70 ? 'var(--success-color)' : (health > 40 ? 'var(--warning-color)' : 'var(--danger-color)');
    };

    const renderChart = (normal, abnormal) => {
        const ctx = document.getElementById('summaryChart').getContext('2d');
        if (summaryChart) summaryChart.destroy();
        summaryChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Healthy', 'Anomalous'],
                datasets: [{
                    data: [normal, abnormal],
                    backgroundColor: ['#3fb950', '#f85149'],
                    borderColor: '#0d1117',
                    borderWidth: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: { display: false }
                },
                cutout: '80%'
            }
        });
    };

    const renderTable = (results) => {
        const tbody = document.querySelector('#sessionTable tbody');
        tbody.innerHTML = '';

        results.forEach((r, idx) => {
            const isAbnormal = r.predicted !== 'Normal';
            const row = document.createElement('tr');

            // Map categories to specific badges
            let categoryClass = 'bg-success';
            if (r.category === 'Half-Open Connection') categoryClass = 'bg-warning';
            if (r.category === 'SYN Flood Attack') categoryClass = 'bg-danger';

            const predictedClass = r.predicted === 'Normal' ? 'bg-success' : 'bg-danger';

            row.innerHTML = `
                <td style="color:var(--text-muted)">#${r.session_id}</td>
                <td style="font-family:monospace; font-size:0.8rem">${r.flow}</td>
                <td style="font-size:0.8rem">${r.events}</td>
                <td><span class="status-badge ${categoryClass}">${r.category || 'Unknown'}</span></td>
                <td><span class="status-badge ${predictedClass}">${r.predicted}</span></td>
            `;
            tbody.appendChild(row);

            // Staggered arrival simulation effect in feed
            setTimeout(() => {
                const type = isAbnormal ? 'danger' : 'info';
                addFeedItem(`Session #${r.session_id} processed -> ${r.category}`, type);
            }, idx * 100);
        });
    };

    btnSim.addEventListener('click', async () => {
        const n = numInput.value || 20;
        btnSim.disabled = true;
        statusMsg.textContent = 'Injecting packets and running neural analysis...';

        try {
            const response = await fetch(`/simulate?n=${n}`);
            const data = await response.json();
            simulationData = data.results;

            eventFeed.innerHTML = '';
            renderTable(data.results);
            renderChart(data.normal_count, data.abnormal_count);
            updateMetrics(data);

            statusMsg.textContent = 'Process complete. Grid state synchronized.';
        } catch (err) {
            statusMsg.textContent = 'Critical failure in analysis pipeline.';
            console.error(err);
        } finally {
            btnSim.disabled = false;
        }
    });

    btnExport.addEventListener('click', () => {
        if (simulationData.length === 0) return alert('No data to export.');
        const blob = new Blob([JSON.stringify(simulationData, null, 2)], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `smartgrid_audit_${Date.now()}.json`;
        a.click();
        URL.revokeObjectURL(url);
    });
});
