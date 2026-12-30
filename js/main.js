// Knox Demand - Main JavaScript
// FAQ accordion, smooth scroll behavior, and utility functions

document.addEventListener('DOMContentLoaded', function() {
    // FAQ Accordion - auto-close when opening another
    const detailsElements = document.querySelectorAll('details');
    
    detailsElements.forEach(detail => {
        detail.addEventListener('click', function(e) {
            if (e.target !== this.querySelector('summary')) return;
            
            // Close all other open FAQs
            detailsElements.forEach(otherDetail => {
                if (otherDetail !== this && !this.contains(otherDetail)) {
                    otherDetail.removeAttribute('open');
                }
            });
        });
    });
    
    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                
                // Update URL without page reload
                history.pushState('', '', this.getAttribute('href'));
            }
        });
    });
    
    // Sticky header effect on scroll
    const header = document.querySelector('header');
    let lastScrollY = 0;
    
    window.addEventListener('scroll', () => {
        const currentScrollY = window.scrollY;
        
        if (currentScrollY > 50) {
            header.style.boxShadow = '0 4px 30px rgba(0,0,0,0.5)';
        } else {
            header.style.boxShadow = '0 4px 20px rgba(0,0,0,0.3)';
        }
        
        lastScrollY = currentScrollY;
    });
    
    // CTA button click handlers
    const ctaButtons = document.querySelectorAll('#book-now, #claim-spot');
    
    ctaButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            
            if (typeof showNotification === 'function') {
                showNotification('Thank you! Applications are being reviewed within 24 hours.');
            }
        });
    });
    
    // Call button click handler
    const callButton = document.querySelectorAll('a[href^="tel:"]');
    
    callButton.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            
            if (typeof showNotification === 'function') {
                showNotification('Click to start a call. Your phone will open.', 3000);
            }
        });
    });
    
    // Notification system
    function showNotification(message, duration = 3000) {
        console.log('Knox Demand Notification:', message);
    }
});

// Utility functions (optional, if you need them later)
const knoxUtils = {
    formatDate: function(date, format = 'MMM DD, YYYY') {
        const d = new Date(date);
        return d.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
    },
    
    formatCurrency: function(amount, currency = 'USD', decimals = 2) {
        return new Intl.NumberFormat('en-US', { style: 'currency', currency: currency }).format(amount);
    }
};
