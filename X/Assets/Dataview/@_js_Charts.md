
```dataviewjs
const pages = dv.pages()
    .where(p => p.subject)  // Consider only notes with a subject/hub defined
    .where(p => !p.file.path.startsWith("X/"))

const subjectCounts = {}

// Count unique values (subject as a string or an array)
for (let page of pages) {
    let subjects = Array.isArray(page.subject) ? page.subject : [page.subject]

    for (let subject of subjects) {
        if (subject in subjectCounts) {
            subjectCounts[subject] += 1
        } else {
            subjectCounts[subject] = 1
        }
    }
}

// Sort by descending count
const sortedEntries = Object.entries(subjectCounts).sort((a, b) => b[1] - a[1])

const labels = sortedEntries.map(entry => entry[0])
const data = sortedEntries.map(entry => entry[1])

const chartData = {
    type: 'bar',
    data: {
        labels: labels,
        datasets: [{
            label: 'Unique subject count',
            data: data,
            backgroundColor: 'rgba(255, 159, 64, 0.2)',
            borderColor: 'rgba(255, 159, 64, 1)',
            borderWidth: 1
        }]
    },
    options: {
        indexAxis: 'y',
        scales: {
            x: {
                beginAtZero: true,
                ticks: {
                    precision: 0
                }
            }
        },
        plugins: {
            legend: {
                display: false
            },
            tooltip: {
                callbacks: {
                    label: function(context) {
                        return `${context.label}: ${context.raw} notes`;
                    }
                }
            }
        }
    }
}

window.renderChart(chartData, this.container)

```
