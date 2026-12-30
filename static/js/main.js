document.querySelectorAll('.nav-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
    btn.classList.add('active');
    const target = btn.dataset.tab;
    document.getElementById(target).classList.add('active');
  });
});

function setPreset(text) {
  document.getElementById('reviewInput').value = text;
}

async function analyzeSentiment() {
  const input = document.getElementById('reviewInput').value.trim();
  const resultBox = document.getElementById('resultBox');
  if (!input) {
    alert('Silakan masukkan teks ulasan game terlebih dahulu.');
    return;
  }
  const btn = document.getElementById('analyzeBtn');
  btn.textContent = 'Menganalisis...';
  btn.disabled = true;

  try {
    const res = await fetch('/api/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text: input })
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || 'Terjadi kesalahan.');

    const pillClass = data.prediction === 'Positif' ? 'positif' : 'negatif';
    document.getElementById('predBadge').className = 'pill ' + pillClass;
    document.getElementById('predBadge').textContent = 'Sentimen: ' + data.prediction + ' (' + data.confidence + '%)';
    document.getElementById('cleanTextOut').textContent = data.cleaned_text || '(kosong)';
    document.getElementById('probPos').textContent = (data.probabilities.Positif ?? 0) + '%';
    document.getElementById('probNeg').textContent = (data.probabilities.Negatif ?? 0) + '%';
    resultBox.classList.add('show');
  } catch (err) {
    alert(err.message);
  } finally {
    btn.textContent = 'Prediksi Sentimen SVM';
    btn.disabled = false;
  }
}
