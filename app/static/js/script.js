// Toggle navigasi mobile
document.addEventListener("DOMContentLoaded", () => {
    const mobileBtn = document.getElementById("mobile-menu-btn");
    const mobileMenu = document.getElementById("mobile-menu");

    if (mobileBtn && mobileMenu) {
        mobileBtn.addEventListener("click", () => {
            mobileMenu.classList.toggle("hidden");
        });
    }
});

// Autofill contoh pasien risiko rendah (Normal)
function fillSampleNormal() {
    document.getElementById("patient_name").value = "Andi Pratama";
    document.getElementById("age").value = 41;
    document.getElementById("sex").value = "M";
    document.getElementById("chest_pain_type").value = "ATA";
    document.getElementById("resting_bp").value = 120;
    document.getElementById("cholesterol").value = 195;
    document.getElementById("fasting_bs").value = "0";
    document.getElementById("resting_ecg").value = "Normal";
    document.getElementById("max_hr").value = 172;
    document.getElementById("exercise_angina").value = "N";
    document.getElementById("oldpeak").value = 0.0;
    document.getElementById("st_slope").value = "Up";
}

// Autofill contoh pasien berisiko tinggi (Heart Disease)
function fillSampleRisk() {
    document.getElementById("patient_name").value = "Hendra Wijaya";
    document.getElementById("age").value = 62;
    document.getElementById("sex").value = "M";
    document.getElementById("chest_pain_type").value = "ASY";
    document.getElementById("resting_bp").value = 150;
    document.getElementById("cholesterol").value = 285;
    document.getElementById("fasting_bs").value = "1";
    document.getElementById("resting_ecg").value = "LVH";
    document.getElementById("max_hr").value = 108;
    document.getElementById("exercise_angina").value = "Y";
    document.getElementById("oldpeak").value = 2.6;
    document.getElementById("st_slope").value = "Flat";
}

// Filter pencarian nama pasien pada tabel riwayat
function filterHistoryTable() {
    const input = document.getElementById("search-input");
    const filter = input.value.toLowerCase();
    const table = document.getElementById("history-table");
    if (!table) return;

    const rows = table.getElementsByTagName("tr");
    for (let i = 1; i < rows.length; i++) {
        const nameCell = rows[i].querySelector(".patient-name-cell");
        if (nameCell) {
            const textValue = nameCell.textContent || nameCell.innerText;
            rows[i].style.display = textValue.toLowerCase().includes(filter) ? "" : "none";
        }
    }
}

// Konfirmasi sebelum menghapus data dari PostgreSQL
function confirmDelete(patientName) {
    return confirm(`Apakah Anda yakin ingin menghapus data riwayat prediksi atas nama "${patientName}"?`);
}