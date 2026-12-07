// Pindot handler. Legally distinct from calling traffic enforcers.
// Homepage behaviour: header button scrolls to the link boxes;
// the background video pauses under reduced-motion.
const bgVideo = document.getElementById('bg-video');
if (window.matchMedia('(prefers-reduced-motion: reduce)').matches && bgVideo) {
    bgVideo.pause();
}

const scrollBtn = document.getElementById('scroll-btn');
if (scrollBtn) {
    scrollBtn.addEventListener('click', () => {
        document.querySelector('.third_box')?.scrollIntoView({ behavior: 'smooth' });
    });
}
