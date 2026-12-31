// Knox Demand — Minimal Main Script
document.addEventListener('DOMContentLoaded', function() {
    console.log('Knox Demand Landing Page loaded');
    
    // Add smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
    
    // Newsletter form handler (optional - can be enhanced later)
    const formHandler = (function() {
        return function(form) {
            console.log('Form submitted:', form);
            alert('Thank you for subscribing to Knox Demand newsletter! We will be in touch.');
        };
    })();
});