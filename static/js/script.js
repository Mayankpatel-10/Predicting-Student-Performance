// Advanced animations and interactions
class AnimationManager {
    constructor() {
        this.observer = null;
        this.init();
    }

    init() {
        this.initScrollAnimations();
        this.initFormAnimations();
        this.initButtonAnimations();
        this.initPageTransitions();
    }

    // Scroll animations using Intersection Observer
    initScrollAnimations() {
        this.observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    this.animateOnScroll(entry.target);
                }
            });
        }, {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        });

        // Observe all animate-on-scroll elements
        document.querySelectorAll('.card, .feature-card, .stat-item').forEach(el => {
            el.style.opacity = '0';
            el.style.transform = 'translateY(30px)';
            el.style.transition = 'all 0.6s cubic-bezier(0.4, 0, 0.2, 1)';
            this.observer.observe(el);
        });
    }

    animateOnScroll(element) {
        element.style.opacity = '1';
        element.style.transform = 'translateY(0)';
        
        // Add staggered animation for grids
        if (element.parentElement.classList.contains('grid')) {
            const index = Array.from(element.parentElement.children).indexOf(element);
            element.style.transitionDelay = `${index * 0.1}s`;
        }
    }

    // Form animations and interactions
    initFormAnimations() {
        const formInputs = document.querySelectorAll('.form-control');
        
        formInputs.forEach(input => {
            // Add focus animations
            input.addEventListener('focus', () => {
                input.parentElement.classList.add('focused');
            });
            
            input.addEventListener('blur', () => {
                if (!input.value) {
                    input.parentElement.classList.remove('focused');
                }
            });

            // Real-time validation animation
            input.addEventListener('input', () => {
                this.animateInputValidation(input);
            });
        });
    }

    animateInputValidation(input) {
        if (input.value.trim() !== '') {
            input.style.borderColor = 'var(--primary)';
            input.style.background = 'rgba(44, 85, 48, 0.02)';
        } else {
            input.style.borderColor = 'var(--border)';
            input.style.background = 'var(--bg-white)';
        }
    }

    // Button loading animations
    initButtonAnimations() {
        const submitButtons = document.querySelectorAll('button[type="submit"]');
        
        submitButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                if (button.form?.checkValidity()) {
                    this.showButtonLoading(button);
                }
            });
        });
    }

    showButtonLoading(button) {
        const originalText = button.innerHTML;
        button.innerHTML = `
            <div class="loading-dots">
                <span></span>
                <span></span>
                <span></span>
            </div>
            <span style="margin-left: 8px;">Processing...</span>
        `;
        button.disabled = true;

        // Revert after 3 seconds (for demo)
        setTimeout(() => {
            button.innerHTML = originalText;
            button.disabled = false;
        }, 3000);
    }

    // Page transition animations
    initPageTransitions() {
        // Add page load animation
        document.addEventListener('DOMContentLoaded', () => {
            document.body.classList.add('page-loaded');
            
            // Animate header first
            const header = document.querySelector('.header');
            if (header) {
                header.style.animation = 'fadeInUp 0.8s ease-out';
            }

            // Animate main content with delay
            const mainContent = document.querySelector('.container');
            if (mainContent) {
                mainContent.style.animation = 'fadeIn 0.8s ease-out 0.3s both';
            }
        });
    }

    // Score reveal animation
    animateScoreReveal(scoreElement) {
        scoreElement.classList.add('score-reveal');
        
        // Add confetti effect for high scores
        const score = parseInt(scoreElement.textContent);
        if (score >= 80) {
            this.createConfetti();
        }
    }

    createConfetti() {
        const colors = ['#2C5530', '#4A7C59', '#D4AF37', '#E8C874'];
        const confettiCount = 30;

        for (let i = 0; i < confettiCount; i++) {
            const confetti = document.createElement('div');
            confetti.style.cssText = `
                position: fixed;
                width: 8px;
                height: 8px;
                background: ${colors[Math.floor(Math.random() * colors.length)]};
                border-radius: 1px;
                top: -10px;
                left: ${Math.random() * 100}vw;
                opacity: 0.8;
                z-index: 1000;
                pointer-events: none;
            `;

            document.body.appendChild(confetti);

            // Animate confetti
            const animation = confetti.animate([
                { transform: 'translateY(0) rotate(0deg)', opacity: 1 },
                { transform: `translateY(${window.innerHeight}px) rotate(${360 + Math.random() * 360}deg)`, opacity: 0 }
            ], {
                duration: 2000 + Math.random() * 1000,
                easing: 'cubic-bezier(0.1, 0.8, 0.3, 1)'
            });

            animation.onfinish = () => confetti.remove();
        }
    }

    // Typing animation for text
    typeWriter(element, text, speed = 50) {
        let i = 0;
        element.innerHTML = '';
        
        function type() {
            if (i < text.length) {
                element.innerHTML += text.charAt(i);
                i++;
                setTimeout(type, speed);
            }
        }
        type();
    }
}

// Initialize animations when page loads
document.addEventListener('DOMContentLoaded', () => {
    const animationManager = new AnimationManager();

    // Add loading state to body
    document.body.style.opacity = '0';
    document.body.style.transition = 'opacity 0.5s ease-in-out';

    setTimeout(() => {
        document.body.style.opacity = '1';
    }, 100);

    // Add hover effects to cards
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', () => {
            card.style.transform = 'translateY(-8px)';
        });
        
        card.addEventListener('mouseleave', () => {
            card.style.transform = 'translateY(0)';
        });
    });

    // Animate stats counting
    const animateStats = () => {
        const statNumbers = document.querySelectorAll('.stat-number');
        statNumbers.forEach(stat => {
            const target = parseInt(stat.textContent);
            let current = 0;
            const increment = target / 50;
            const timer = setInterval(() => {
                current += increment;
                if (current >= target) {
                    stat.textContent = target + (stat.textContent.includes('%') ? '%' : '+');
                    clearInterval(timer);
                } else {
                    stat.textContent = Math.floor(current) + (stat.textContent.includes('%') ? '%' : '+');
                }
            }, 40);
        });
    };

    // Start stats animation when they come into view
    const statsObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animateStats();
                statsObserver.unobserve(entry.target);
            }
        });
    });

    const statsSection = document.querySelector('.stats-container');
    if (statsSection) {
        statsObserver.observe(statsSection);
    }
});

// Smooth scroll for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});