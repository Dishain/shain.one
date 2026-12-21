(() => {
  const button = document.querySelector('[data-copy-prompt]');
  const prompt = document.getElementById('agent-prompt');
  const status = document.querySelector('[data-copy-status]');
  if (!button || !prompt || !status) return;
  button.addEventListener('click', async () => {
    const uk = document.documentElement.lang === 'uk';
    try {
      await navigator.clipboard.writeText(prompt.textContent);
      status.textContent = uk ? 'Промпт скопійовано' : 'Prompt copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(prompt);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = uk ? 'Текст виділено. Натисніть Ctrl+C або ⌘C.' : 'Text selected. Press Ctrl+C or ⌘C.';
    }
  });
})();
