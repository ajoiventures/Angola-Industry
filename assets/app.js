(() => {
  const data = window.SEARCH_INDEX || [];
  const input = document.getElementById('searchBox');
  const results = document.getElementById('searchResults');
  if (!input || !results) return;
  const render = (items) => {
    if (!items.length) {
      results.innerHTML = '<div class="result"><strong>No results.</strong><div>Try a title, section, or keyword.</div></div>';
      return;
    }
    results.innerHTML = items.map(item => `
      <a class="result" href="${item.route}">
        <strong>${item.title}</strong>
        <div>${item.section} - ${item.surface}</div>
        <small>${item.path}</small>
      </a>
    `).join('');
  };
  render(data.slice(0, 12));
  input.addEventListener('input', () => {
    const query = input.value.trim().toLowerCase();
    if (!query) {
      render(data.slice(0, 12));
      return;
    }
    const filtered = data.filter(item =>
      [item.title, item.path, item.section, item.surface, item.text, item.tags].join(' ').toLowerCase().includes(query)
    ).slice(0, 25);
    render(filtered);
  });
})();
