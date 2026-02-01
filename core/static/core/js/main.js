document.addEventListener("DOMContentLoaded", function () {

  // ===== COUNTER ANIMATION =====
  const counterElements = document.querySelectorAll(".counter");

  if (counterElements.length > 0) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            const el = entry.target;
            const target = Number(el.dataset.target);
            const duration = 1800;
            const start = performance.now();

            function animate(now) {
              const progress = Math.min((now - start) / duration, 1);
              el.textContent = Math.floor(progress * target);

              if (progress < 1) {
                requestAnimationFrame(animate);
              }
            }

            requestAnimationFrame(animate);
            observer.unobserve(el);
          }
        });
      },
      { threshold: 0.5 }
    );

    counterElements.forEach((el) => observer.observe(el));
  }

  // ===== SWIPER PERANGKAT DESA =====
  if (document.querySelector(".mySwiper")) {
    new Swiper(".mySwiper", {
      slidesPerView: 1,
      spaceBetween: 20,
      loop: true,
      pagination: {
        el: ".swiper-pagination",
        clickable: true,
      },
      navigation: {
        nextEl: ".swiper-button-next",
        prevEl: ".swiper-button-prev",
      },
      breakpoints: {
        640: { slidesPerView: 2 },
        768: { slidesPerView: 3 },
        1024: { slidesPerView: 4 }
      }
    });
  }
});



// === Init AOS ===
AOS.init({
    duration: 800,
    once: true
});

// === Counter Animation ===
const counters = document.querySelectorAll('.counter');
const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const counter = entry.target;
            const target = +counter.getAttribute('data-target');
            const duration = 2000; // 2 detik
            const start = performance.now();

            function update(now) {
                const progress = Math.min((now - start) / duration, 1);
                counter.innerText = Math.floor(progress * target);
                if (progress < 1) requestAnimationFrame(update);
            }
            requestAnimationFrame(update);
            observer.unobserve(counter);
        }
    });
}, { threshold: 0.5 });

counters.forEach(c => observer.observe(c));

// === Hero Carousel Auto Slide ===
const heroCarousel = document.querySelector('#heroCarousel');
if (heroCarousel) {
    new bootstrap.Carousel(heroCarousel, {
        interval: 3000,
        ride: 'carousel',
        pause: false,
        wrap: true
    });
}

// === Dropdown Animation ===
document.addEventListener("DOMContentLoaded", function () {
    const dropdowns = document.querySelectorAll('.dropdown, .dropdown-submenu');
    dropdowns.forEach((dropdown) => {
        dropdown.addEventListener('show.bs.dropdown', function (e) {
            const menu = e.target.querySelector('.dropdown-menu');
            if (menu) {
                menu.style.display = 'block';
                setTimeout(() => {
                    menu.style.opacity = '1';
                    menu.style.transform = 'translateY(0)';
                }, 10);
            }
        });

        dropdown.addEventListener('hide.bs.dropdown', function (e) {
            const menu = e.target.querySelector('.dropdown-menu');
            if (menu) {
                menu.style.opacity = '0';
                menu.style.transform = 'translateY(10px)';
                setTimeout(() => {
                    menu.style.display = 'none';
                }, 300);
            }
        });
    });
});

// === Slider Berita ===
(function(){
    const slider = document.querySelector('.berita-slider');
    if (!slider) return;

    const slides = Array.from(slider.querySelectorAll('.slide'));
    if (slides.length === 0) return;

    let current = 0;

    function show(index) {
        index = (index + slides.length) % slides.length;
        slides.forEach((s, i) => s.classList.toggle('active', i === index));
        current = index;
    }

    slides.forEach((s, i) => s.classList.toggle('active', i === 0));

    const nextBtn = slider.querySelector('.next');
    const prevBtn = slider.querySelector('.prev');

    if (nextBtn) nextBtn.addEventListener('click', e => { e.preventDefault(); show(current + 1); resetTimer(); });
    if (prevBtn) prevBtn.addEventListener('click', e => { e.preventDefault(); show(current - 1); resetTimer(); });

    let timer = setInterval(() => show(current + 1), 5000);
    function resetTimer() {
        clearInterval(timer);
        timer = setInterval(() => show(current + 1), 5000);
    }

    slider.addEventListener('mouseenter', () => clearInterval(timer));
    slider.addEventListener('mouseleave', () => resetTimer());
})();
