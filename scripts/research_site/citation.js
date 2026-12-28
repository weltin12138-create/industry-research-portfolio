(() => {
  'use strict';
  const button = document.querySelector('[data-copy-citation]');
  const text = document.getElementById('citation-text');
  if (!button || !text) return;
  const status = button.parentNode.querySelector('[role="status"]');
  const en = document.documentElement.lang === 'en';
  button.hidden = false;
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(text.textContent);
      status.textContent = en ? 'Citation copied.' : '引用已复制。';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(text);
      const selection = window.getSelection();
      if (selection) {
        selection.removeAllRanges(); selection.addRange(range);
        status.textContent = en ? 'Citation selected. Use your device’s Copy command.' : '引用已选中，可使用设备的复制命令。';
      }
    }
  });
})();
