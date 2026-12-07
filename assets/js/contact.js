// Contact form: frontend-only confirmation (no backend by design).
const contactForm = document.getElementById('contact-form');
const contactNote = document.getElementById('contact-note');
if (contactForm) {
    contactForm.addEventListener('submit', (event) => {
        event.preventDefault();
        if (contactNote) {
            contactNote.textContent = 'Na-receive namin. Reply within 3-5 business days, or when traffic moves.';
        }
        contactForm.reset();
    });
}
