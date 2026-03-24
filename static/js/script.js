let scoreChartInstance = null;
let radarChartInstance = null;

document.getElementById('uploadForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // UI Loading State
    const btnText = document.getElementById('btnText');
    const spinner = document.getElementById('loadingSpinner');
    const submitBtn = document.getElementById('submitBtn');
    
    btnText.innerText = "Analyzing...";
    spinner.classList.remove('hidden');
    submitBtn.disabled = true;

    const formData = new FormData();
    formData.append('file1', document.getElementById('file1').files[0]);
    formData.append('file2', document.getElementById('file2').files[0]);

    try {
        const response = await fetch('/', { method: 'POST', body: formData });
        const data = await response.json();

        if(data.success) {
            displayResults(data);
        } else {
            alert(data.error);
        }
    } catch (err) {
        alert("An error occurred during analysis. Make sure the backend is running.");
        console.error(err);
    } finally {
        // Restore UI State
        btnText.innerText = "Run Analysis";
        spinner.classList.add('hidden');
        submitBtn.disabled = false;
    }
});

function displayResults(data) {
    // Show hidden panels
    document.getElementById('resultsPanel').classList.remove('hidden');
    document.getElementById('codeViewer').classList.remove('hidden');
    document.getElementById('downloadPdfBtn').classList.remove('hidden');

    // Number formatting
    const lexScore = Number(data.scores.lexical).toFixed(2);
    const semScore = Number(data.scores.semantic).toFixed(2);
    const comScore = Number(data.scores.combined).toFixed(2);

    // Update Breakdown Bars
    document.getElementById('lexicalText').innerText = `${lexScore}%`;
    document.getElementById('lexicalBar').style.width = `${lexScore}%`;

    document.getElementById('semanticText').innerText = `${semScore}%`;
    document.getElementById('semanticBar').style.width = `${semScore}%`;

    // Update Gauge & Radar Charts
    document.getElementById('scoreText').innerText = `${comScore}%`;
    renderGaugeChart(comScore);
    renderRadarChart(lexScore, semScore, comScore);

    // Update Code Viewer Labels
    document.getElementById('labelFile1').innerText = data.filename1;
    document.getElementById('labelFile2').innerText = data.filename2;
    
    // --- EXACT MATCH HIGHLIGHTING (RED-PEN) LOGIC ---
    
    // 1. Generate standard syntax highlighting using highlight.js directly on the strings
    // We try to auto-detect language, falling back to python
    const hljs1 = hljs.highlightAuto(data.code1).value.split('\n');
    const hljs2 = hljs.highlightAuto(data.code2).value.split('\n');

    // 2. Build the final HTML by wrapping matching lines in red blocks
    const cb1 = document.getElementById('codeBlock1');
    const cb2 = document.getElementById('codeBlock2');

    cb1.innerHTML = applyRedPenHighlight(hljs1, data.opcodes, true);
    cb2.innerHTML = applyRedPenHighlight(hljs2, data.opcodes, false);
}

// Helper function to map difflib opcodes to lines
function applyRedPenHighlight(highlightedLines, opcodes, isFile1) {
    let finalHtml = "";
    
    for(let i = 0; i < highlightedLines.length; i++) {
        // Find which opcode block this line falls into
        let currentOp = opcodes.find(op => {
            if (isFile1) return i >= op[1] && i < op[2];
            else return i >= op[3] && i < op[4];
        });
        
        let lineContent = highlightedLines[i].trim() === '' ? ' ' : highlightedLines[i];
        
        // If the block is "equal" (an exact match between files), highlight it red
        // (Using a dark transparent red so it works with the dark theme)
        if (currentOp && currentOp[0] === 'equal' && highlightedLines[i].trim() !== '') {
            finalHtml += `<div class="bg-red-500/30 px-2 rounded w-full">${lineContent}</div>\n`;
        } else {
            finalHtml += `<div class="px-2 w-full">${lineContent}</div>\n`;
        }
    }
    return finalHtml;
}

// Chart.js Gauge Rendering
function renderGaugeChart(score) {
    const ctx = document.getElementById('scoreChart').getContext('2d');
    
    let ringColor = '#10B981'; // Green
    if(score > 50) ringColor = '#F59E0B'; // Yellow
    if(score > 80) ringColor = '#EF4444'; // Red

    if (scoreChartInstance) scoreChartInstance.destroy();

    scoreChartInstance = new Chart(ctx, {
        type: 'doughnut',
        data: {
            datasets: [{
                data: [score, 100 - score],
                backgroundColor: [ringColor, '#E5E7EB'],
                borderWidth: 0,
                circumference: 270,
                rotation: 225,
            }]
        },
        options: {
            cutout: '85%',
            responsive: true,
            maintainAspectRatio: false,
            animation: { animateScale: true, animateRotate: true },
            plugins: { tooltip: { enabled: false } }
        }
    });
}

// Chart.js Radar Rendering
function renderRadarChart(lexical, semantic, combined) {
    const ctx = document.getElementById('radarChart').getContext('2d');
    
    if (radarChartInstance) radarChartInstance.destroy();

    radarChartInstance = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: ['Lexical (Structure)', 'Semantic (Meaning)', 'Combined Score'],
            datasets: [{
                label: 'Similarity %',
                data: [lexical, semantic, combined],
                backgroundColor: 'rgba(79, 70, 229, 0.2)', // Indigo transparent
                borderColor: 'rgba(79, 70, 229, 1)',
                pointBackgroundColor: 'rgba(79, 70, 229, 1)',
                borderWidth: 2,
            }]
        },
        options: {
            scales: {
                r: { 
                    angleLines: { display: true },
                    suggestedMin: 0,
                    suggestedMax: 100
                }
            },
            maintainAspectRatio: false
        }
    });
}

// PDF Generation Logic
document.getElementById('downloadPdfBtn').addEventListener('click', () => {
    const element = document.getElementById('resultsPanel');
    
    // Temporarily hide the PDF button so it isn't printed in the PDF
    document.getElementById('downloadPdfBtn').classList.add('hidden');
    
    const opt = {
        margin:       0.5,
        filename:     `Plagiarism_Report_${document.getElementById('labelFile1').innerText}.pdf`,
        image:        { type: 'jpeg', quality: 0.98 },
        html2canvas:  { scale: 2 },
        jsPDF:        { unit: 'in', format: 'letter', orientation: 'portrait' }
    };
    
    html2pdf().set(opt).from(element).save().then(() => {
        // Bring the button back after download initiates
        document.getElementById('downloadPdfBtn').classList.remove('hidden');
    });
});