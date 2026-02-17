/**
 * Fundamentos Digitales - Main App Logic
 */

const App = {
    data: {
        chapters: []
    },

    async init(options = {}) {
        this.root = options.root || '.';
        console.log('App Initializing with root:', this.root);
        await this.loadComponents();
        await this.loadChapters();
        this.renderSidebar();
        this.setupTheme();
        this.setupMobileMenu();
        this.highlightCurrentChapter();
    },

    async loadComponents() {
        const components = [
            { id: 'navbar-container', url: `${this.root}/components/navbar.html` },
            { id: 'sidebar-container', url: `${this.root}/components/sidebar.html` }
        ];

        for (const comp of components) {
            const container = document.getElementById(comp.id);
            if (container) {
                try {
                    const response = await fetch(comp.url);
                    if (response.ok) {
                        let html = await response.text();
                        // Fix relative links in components
                        html = html.replace(/href="\.\.\//g, `href="${this.root}/`);
                        html = html.replace(/src="\.\.\//g, `src="${this.root}/`);
                        container.innerHTML = html;

                        // Re-run setup if navbar loaded late
                        if (comp.id === 'navbar-container') this.setupMobileMenu();
                    } else {
                        console.error(`Failed to load component: ${comp.url}`);
                    }
                } catch (error) {
                    console.error(`Error loading component ${comp.url}:`, error);
                }
            }
        }
    },

    async loadChapters() {
        try {
            const response = await fetch(`${this.root}/data/chapters.json`);
            this.data.chapters = await response.json();
            console.log('Chapters loaded:', this.data.chapters.length);
        } catch (error) {
            console.error('Error loading chapters:', error);
        }
    },

    highlightCurrentChapter() {
        const currentPath = window.location.pathname;
        const links = document.querySelectorAll('.chapter-link');

        links.forEach(link => {
            // Get the chapter base path from the link (e.g., chapters/01-datos)
            // href is absolute here usually, so we check if currentPath contains the chapter folder
            const href = link.getAttribute('href');
            // We want to match if we are INSIDE that chapter folder
            // Example href: ../../chapters/01-datos/teoria.html
            // We extract: chapters/01-datos

            const match = href.match(/chapters\/[^\/]+/);
            if (match && currentPath.includes(match[0])) {
                link.classList.add('active');
            }
        });
    },

    setupMobileMenu() {
        const btn = document.getElementById('menu-toggle');
        const sidebar = document.querySelector('.sidebar');

        if (btn && sidebar) {
            // Remove old listeners to avoid duplicates if called multiple times
            const newBtn = btn.cloneNode(true);
            btn.parentNode.replaceChild(newBtn, btn);

            newBtn.addEventListener('click', () => {
                sidebar.classList.toggle('show');
            });

            // Close when clicking outside
            document.addEventListener('click', (e) => {
                if (window.innerWidth <= 768 &&
                    sidebar.classList.contains('show') &&
                    !sidebar.contains(e.target) &&
                    !newBtn.contains(e.target)) {
                    sidebar.classList.remove('show');
                }
            });
        }
    },

    renderSidebar() {
        const sidebarNav = document.getElementById('sidebar-nav');
        if (!sidebarNav) return;

        if (this.data.chapters.length === 0) {
            sidebarNav.innerHTML = '<p class="p-4">No hay capítulos disponibles.</p>';
            return;
        }

        let html = '<ul class="flex flex-col gap-xs">';
        this.data.chapters.forEach(chapter => {
            html += `
                <li class="chapter-item">
                    <a href="${this.root}/${chapter.path}/teoria.html" class="chapter-link">
                        ${chapter.title}
                    </a>
                </li>
            `;
        });
        html += '</ul>';
        sidebarNav.innerHTML = html;
    },

    setupTheme() {
        // Simple theme toggle logic placeholder
        // const currentTheme = localStorage.getItem('theme') || 'light';
        // document.documentElement.setAttribute('data-theme', currentTheme);
    }
};

// Don't auto-init, let the page do it with config
// document.addEventListener('DOMContentLoaded', () => {
//     App.init();
// });
