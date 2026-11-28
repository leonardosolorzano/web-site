// Footer year
document.getElementById('year').textContent = new Date().getFullYear();

// Dark mode toggle
const setTheme = (theme) => {
    if (theme === 'auto') {
        document.documentElement.setAttribute('data-bs-theme',
            window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    } else {
        document.documentElement.setAttribute('data-bs-theme', theme);
    }
    localStorage.setItem('theme', theme);

    const themeText = { light: '🌝 Light', dark: '🌚 Dark', auto: '🌗 Auto' };
    document.getElementById('bd-theme-text').textContent = themeText[theme];
};

document.querySelectorAll('[data-bs-theme-value]').forEach(button => {
    button.addEventListener('click', () => setTheme(button.getAttribute('data-bs-theme-value')));
});

setTheme(localStorage.getItem('theme') || 'auto');
