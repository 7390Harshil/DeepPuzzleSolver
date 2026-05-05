const fileInput = document.getElementById("fileInput");
const solveBtn = document.getElementById("solveBtn");
const preview = document.getElementById("preview");
const result = document.getElementById("result");
const loader = document.getElementById("loader");
const statusText = document.getElementById("status-text");

// Handle selection
fileInput.addEventListener("change", function() {
    const file = this.files[0];
    if (file) {
        // Clear previous result
        result.style.display = "none";
        
        // Show preview
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
        statusText.innerText = "Image Loaded: " + file.name;
        statusText.style.color = "#4caf50";
    }
});

solveBtn.addEventListener("click", async function(e) {
    e.preventDefault(); // STOP THE REFRESH

    const file = fileInput.files[0];
    if (!file) {
        statusText.innerText = "Error: Please select an image first";
        statusText.style.color = "#ff5252";
        return;
    }

    // UI Updates
    loader.style.display = "block";
    result.style.display = "none";
    statusText.innerText = "Processing puzzle... please wait";
    statusText.style.color = "#ff9800";

    const formData = new FormData();
    formData.append("file", file);

    try {
        const response = await fetch("http://127.0.0.1:5000/upload", {
            method: "POST",
            body: formData
        });

        if (!response.ok) throw new Error("Server error (Check app.py)");

        const blob = await response.blob();
        
        // Success
        const imageURL = URL.createObjectURL(blob);
        result.src = imageURL;
        
        // Transition UI
        loader.style.display = "none";
        result.style.display = "block";
        statusText.innerText = "Puzzle Solved Successfully!";
        statusText.style.color = "#4caf50";

    } catch (error) {
        loader.style.display = "none";
        statusText.innerText = "Error: " + error.message;
        statusText.style.color = "#ff5252";
        console.error(error);
    }
});