const form = document.querySelector('#contact');
const status = document.querySelector('#formStatus');

form?.addEventListener('submit', async (event) => {
  event.preventDefault();
  const payload = Object.fromEntries(new FormData(form).entries());
  status.textContent = 'Submitting...';
  const response = await fetch('/api/leads', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  const data = await response.json();
  status.textContent = response.ok ? data.message : 'Please check your details and try again.';
  if (response.ok) form.reset();
});
