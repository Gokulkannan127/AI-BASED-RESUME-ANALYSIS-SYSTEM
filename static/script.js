// Animate resume score from 0 to actual percentage
document.addEventListener('DOMContentLoaded', () => {
    const progress = document.querySelector('.progress');
    if (!progress) return; // exit if no progress bar on page

    let width = 0;
    const target = parseInt(progress.textContent) || 0; // get score from Flask
    progress.textContent = '0%';

    const interval = setInterval(() => {
        if (width >= target) {
            clearInterval(interval);
            progress.textContent = target + '%';
        } else {
            width++;
            progress.textContent = width + '%';
            progress.style.width = width + '%';
        }
    }, 20);// adjust speed if needed

    const badges = document.querySelectorAll('.badge');
badges.forEach((badge, i) => {
    badge.style.opacity = 0;
    setTimeout(() => {
        badge.style.transition = 'opacity 0.5s, transform 0.5s';
        badge.style.opacity = 1;
        badge.style.transform = 'scale(1.1)';
    }, i*100); // stagger animation

    const roles = document.querySelectorAll('.roles-list li');
roles.forEach((role, i) => {
    role.style.opacity = 0;
    setTimeout(() => { role.style.transition='opacity 0.5s'; role.style.opacity=1; }, i*150);


    const suggestions = document.querySelectorAll('.suggestions li');
suggestions.forEach((s, i) => {
    s.style.opacity = 0;
    s.style.transform = 'translateY(20px)';
    setTimeout(() => {
        s.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        s.style.opacity = 1;
        s.style.transform = 'translateY(0)';
    }, i * 100); // stagger effect
});
});
});

});