const layar = document.getElementById('layar');
const tombol = document.querySelectorAll('button');

tombol.forEach(btn => {
  btn.addEventListener('click', () => {
    if (btn.textContent === 'C') {
      layar.value = '';
    } else if (btn.textContent === '=') {
      try {
        layar.value = eval(layar.value);
      } catch {
        layar.value = 'Error';
      }
    } else {
      layar.value += btn.textContent;
    }
  });
});
