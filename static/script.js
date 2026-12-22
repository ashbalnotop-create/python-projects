
const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const fileList = document.getElementById('file-list');
const convertBtn = document.getElementById('convert-btn');

let selectedFile = null;

dropZone.addEventListener('click', () => fileInput.click());
fileInput.addEventListener('change', (e) => handleFile(e.target.files[0]));

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('border-blue-400');
    if (e.dataTransfer.files.length > 0) {
        handleFile(e.dataTransfer.files[0]);
    }
});

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('border-blue-400');
});

dropZone.addEventListener('dragleave', () => {
    dropZone.classList.remove('border-blue-400');
});

function handleFile(file) {
    selectedFile = file;
    fileList.innerHTML = '';

    const item = document.createElement('div');
    item.className = 'p-3 bg-gray-50 rounded flex justify-between items-center';
    item.innerHTML = `<span>${file.name}</span><span class="text-sm text-gray-400">(${(file.size / 1024 / 1024).toFixed(2)} MB)</span>`;
    fileList.appendChild(item);

    convertBtn.classList.remove('hidden');
}

convertBtn.addEventListener('click', async () => {
    if (!selectedFile) return;

    convertBtn.disabled = true;
    convertBtn.textContent = 'Converting...';

    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
        const response = await fetch('/api/convert', {
            method: 'POST',
            body: formData
        });

        const result = await response.json();

        if (response.ok && result.success) {
            fileList.innerHTML += `
                <div class="p-3 bg-green-50 text-green-700 rounded flex justify-between items-center mt-2">
                    <span>Conversion complete!</span>
                    <a href="${result.download_url}" class="underline font-semibold" download>Download PDF</a>
                </div>
            `;
            convertBtn.classList.add('hidden');
        } else {
            alert('Conversion failed: ' + (result.detail || 'Unknown error'));
        }
    } catch (err) {
        alert('Network error during conversion.');
        console.error(err);
    } finally {
        convertBtn.disabled = false;
        convertBtn.textContent = 'Convert to PDF';
    }
});
