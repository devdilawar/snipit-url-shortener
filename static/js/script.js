document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('shortenForm');
  const input = document.getElementById('originalUrl');
  const resultBox = document.getElementById('shortenResult');
  const submitBtn = form.querySelector('.shorten-form__submit');

  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const longUrl = input.value.trim();
    if (!longUrl) return;

    const originalText = submitBtn.textContent;
    submitBtn.textContent = 'Shortening...';
    submitBtn.disabled = true;

    try {
      const response = await fetch('/shorten', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ original_url: longUrl })
      });

      if (!response.ok) {
        throw new Error('Server error');
      }

      const data = await response.json();
      showResult(data.short_url);
    } catch (err) {
      resultBox.innerHTML = 'Something went wrong. Please try again.';
      resultBox.classList.remove('is-filled');
    } finally {
      submitBtn.textContent = originalText;
      submitBtn.disabled = false;
    }
  });

  function showResult(shortUrl) {
    resultBox.classList.add('is-filled');
    resultBox.innerHTML = `
      <a href="${shortUrl}" target="_blank" class="shorten-result__link">${shortUrl}</a>
      <button type="button" class="shorten-result__copy" id="copyBtn">Copy</button>
    `;

    document.getElementById('copyBtn').addEventListener('click', () => {
      navigator.clipboard.writeText(shortUrl);
      const copyBtn = document.getElementById('copyBtn');
      copyBtn.textContent = 'Copied!';
      setTimeout(() => (copyBtn.textContent = 'Copy'), 1500);
    });
  }
});