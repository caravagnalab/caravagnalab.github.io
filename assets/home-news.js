const newsStage = document.querySelector('.home-news-stage');
const newsSection = newsStage.closest('.home-news');
const newsSlides = [...newsStage.querySelectorAll('.home-news-slide')];
const reduceNewsMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
let newsIndex = 0;

function moveNews(step) {
  newsSlides[newsIndex].hidden = true;
  newsIndex = (newsIndex + step + newsSlides.length) % newsSlides.length;
  newsSlides[newsIndex].hidden = false;
}

for (const button of newsSection.querySelectorAll('[data-news-step]')) {
  button.addEventListener('click', () => moveNews(Number(button.dataset.newsStep)));
}

if (newsSlides.length > 1) {
  window.setInterval(() => {
    if (reduceNewsMotion.matches || document.hidden || newsSection.matches(':hover, :focus-within')) return;
    moveNews(1);
  }, 6000);
}
