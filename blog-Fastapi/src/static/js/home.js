// "Load more" pagination for the home page.
// Consume el endpoint público de la API: GET /api/posts?skip=N&limit=N
// que devuelve { posts: [...], total, skip, limit, has_more }.
const postsContainer = document.getElementById('postsContainer');
const loadMoreBtn = document.getElementById('loadMoreBtn');

// Valores renderizados por el servidor (data-*), con respaldo por defecto.
const limit = parseInt(postsContainer.dataset.limit, 10) || 5;
let currentOffset = limit;
let hasMore = postsContainer.dataset.hasMore === 'true';

function escapeHtml(value) {
    if (!value) return '';
    return value
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#039;');
}

function formatDate(dateString) {
    const date = new Date(dateString);
    if (Number.isNaN(date.getTime())) return '';
    const months = [
        'January', 'February', 'March', 'April', 'May', 'June',
        'July', 'August', 'September', 'October', 'November', 'December'
    ];
    return `${months[date.getMonth()]} ${date.getDate()}, ${date.getFullYear()}`;
}

// Crea el HTML de un post (misma estructura que el servidor renderiza).
function createPostHTML(post) {
    const text = post.summary || post.content || '';
    return `
      <article class="content-section py-3 px-4 mb-4">
        <div class="d-flex align-items-start gap-4">
          <img class="rounded-circle article-img flex-shrink-0" src="/static/images/default.jpg" alt="profile picture" width="64" height="64" loading="lazy">
          <div class="flex-grow-1">
            <div class="article-metadata mb-2">
              <a class="me-2" href="/users/${post.author.id}">${escapeHtml(post.author.full_name)}</a>
              <small class="text-body-secondary">${formatDate(post.created_at)}</small>
            </div>
            <h2>
              <a class="article-title" href="/posts/${escapeHtml(post.slug)}">${escapeHtml(post.title)}</a>
            </h2>
            <p class="article-content">${escapeHtml(text)}</p>
          </div>
        </div>
      </article>
    `;
}

// Carga la siguiente página de posts desde la API.
async function loadMorePosts() {
    loadMoreBtn.disabled = true;
    loadMoreBtn.textContent = 'Loading...';

    let errorOccurred = false;

    try {
        const response = await fetch(`/api/posts?skip=${currentOffset}&limit=${limit}`);

        if (!response.ok) {
            throw new Error('Failed to fetch posts');
        }

        const data = await response.json();

        // Agregamos los nuevos posts al final del contenedor.
        for (const post of data.posts) {
            postsContainer.insertAdjacentHTML('beforeend', createPostHTML(post));
        }

        // Actualizamos el estado de paginación.
        currentOffset += data.posts.length;
        hasMore = data.has_more;

        // Ocultamos el botón si no quedan más posts.
        if (!hasMore) {
            loadMoreBtn.classList.add('d-none');
        }
    } catch (error) {
        errorOccurred = true;
        console.error('Error loading posts:', error);
        loadMoreBtn.textContent = 'Error - Click to Retry';
        loadMoreBtn.disabled = false;
    } finally {
        if (!errorOccurred && hasMore) {
            loadMoreBtn.disabled = false;
            loadMoreBtn.textContent = 'Load More Posts';
        }
    }
}

// Asociamos el handler solo si el botón existe en la página.
if (loadMoreBtn) {
    loadMoreBtn.addEventListener('click', loadMorePosts);
}