document.getElementById('predictForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const year = document.getElementById('year').value;
    const month = document.getElementById('month').value;
    const resultDiv = document.getElementById('result');
    const displayVal = document.getElementById('predictionValue');
    const btn = document.getElementById('submitBtn');

    // Visual feedback
    btn.innerHTML = "Calculating...";
    btn.style.opacity = "0.7";

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ year, month })
        });

        const data = await response.json();

        if (data.prediction !== undefined) {
            // Success! Remove hidden class and update text
            displayVal.innerHTML = `${data.prediction} <small>mm</small>`;
            resultDiv.classList.remove('hidden');
            resultDiv.style.display = "block"; // Force display
        } else {
            alert("Error: " + (data.error || "Unknown issue"));
        }
    } catch (err) {
        alert("Server connection failed. Is app.py running?");
    } finally {
        btn.innerHTML = "Analyze Patterns";
        btn.style.opacity = "1";
    }
});