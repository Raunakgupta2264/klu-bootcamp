const API_BASE = 'http://localhost:8000';

/**
 * Send a chat message to the TechCorp AI Agent.
 * @param {string} question
 * @param {string|null} sessionId
 * @returns {Promise<{session_id: string, question: string, answer: string, sources: Array}>}
 */
export async function sendMessage(question, sessionId = null) {
    const body = { question };
    if (sessionId) body.session_id = sessionId;

    const res = await fetch(`${API_BASE}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
    });

    if (!res.ok) {
        const err = await res.json().catch(() => ({ detail: res.statusText }));
        throw new Error(err.detail || 'Failed to get response');
    }

    return res.json();
}

/**
 * Check backend health status.
 * @returns {Promise<{status: string, model: string, vectorstore: string}>}
 */
export async function getHealth() {
    const res = await fetch(`${API_BASE}/health`);
    if (!res.ok) throw new Error('Backend unreachable');
    return res.json();
}
