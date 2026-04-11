 const firstUpload = document.getElementById('firstUpload');
        const secondUpload = document.getElementById('secondUpload');
        const fileInput = document.getElementById('fileInput');

        firstUpload.addEventListener('dragover', (e) => {
            e.preventDefault();
            firstUpload.classList.add('dragover');
        });

        firstUpload.addEventListener('dragleave', () => {
            firstUpload.classList.remove('dragover');
        });

        firstUpload.addEventListener('drop', (e) => {
            e.preventDefault();
            firstUpload.classList.remove('dragover');
            handleFile(e.dataTransfer.files[0]);
        });

        firstUpload.addEventListener('click', () => {
            fileInput.click();
        });

        fileInput.addEventListener('change', (e) => {
            handleFile(e.target.files[0]);
        });

        function handleFile(file) {
            const reader = new FileReader();
            reader.onload = (e) => {
                const img = document.getElementById('img-one');
                img.src = e.target.result;
                secondUpload.appendChild(img);
            };
            reader.readAsDataURL(file);
        }