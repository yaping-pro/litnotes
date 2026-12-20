// Live search on the index page via the JSON API.
const input = document.querySelector('input[name="q"]');
const list = document.getElementById('live-results');
const count = document.getElementById('live-count');

if (input && list) {
  let timer = null;
  input.addEventListener('input', () => {
    clearTimeout(timer);
    timer = setTimeout(async () => {
      const q = encodeURIComponent(input.value.trim());
      const res = await fetch(`/api/papers?q=${q}`);
      if (!res.ok) return;
      const data = await res.json();
      list.innerHTML = '';
      data.papers.forEach((p) => {
        const li = document.createElement('li');
        li.textContent = `${p.title} — ${p.authors} (${p.year})`;
        list.appendChild(li);
      });
      count.textContent = `${data.papers.length} match(es)`;
    }, 250);
  });
}
