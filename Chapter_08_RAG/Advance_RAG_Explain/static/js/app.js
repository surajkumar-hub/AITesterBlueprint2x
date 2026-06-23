// Section Switching Logic
function showSection(sectionId) {
    document.querySelectorAll('.section').forEach(s => s.style.display = 'none');
    document.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
    
    document.getElementById(sectionId).style.display = 'block';
    event.currentTarget.classList.add('active');
}

// Ingestion Logic
const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');

dropZone.onclick = () => fileInput.click();

fileInput.onchange = (e) => {
    const file = e.target.files[0];
    if (file) handleFileUpload(file);
};

dropZone.ondragover = (e) => {
    e.preventDefault();
    dropZone.classList.add('active');
};

dropZone.ondragleave = () => dropZone.classList.remove('active');

dropZone.ondrop = (e) => {
    e.preventDefault();
    const file = e.dataTransfer.files[0];
    if (file) handleFileUpload(file);
};

async function handleFileUpload(file) {
    const formData = new FormData();
    formData.append('file', file);
    
    dropZone.innerHTML = '<div class="loader"></div><p style="margin-top: 1rem;">Vectorizing 5000+ potential rows...</p>';
    
    try {
        const response = await fetch('/api/upload', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();
        
        if (data.status === 'success') {
            renderIngestionResults(data);
        } else {
            alert("Error: " + data.error);
            resetDropZone();
        }
    } catch (err) {
        console.error(err);
        resetDropZone();
    }
}

function resetDropZone() {
    dropZone.innerHTML = `
        <i class="fas fa-cloud-upload-alt"></i>
        <h3>Click or Drag CSV/Excel here</h3>
        <p style="color: var(--text-secondary); margin-top: 0.5rem;">Supports .csv, .xls, .xlsx</p>
    `;
}

function renderIngestionResults(data) {
    const preview = document.getElementById('chunkPreview');
    const explorer = document.getElementById('fullExplorer');
    const resultSection = document.getElementById('ingestionResult');
    
    preview.innerHTML = '';
    explorer.innerHTML = '';
    resultSection.style.display = 'block';
    
    data.preview.forEach(chunk => {
        const card = createChunkCard(chunk);
        preview.appendChild(card.cloneNode(true));
        explorer.appendChild(card);
    });
    
    resetDropZone();
    dropZone.innerHTML = `<i class="fas fa-check-circle" style="color: #22c55e;"></i><h3>Successfully Ingested!</h3><p>${data.total_chunks} chunks created from ${data.total_rows} test cases.</p>`;
}

function createChunkCard(chunk) {
    const div = document.createElement('div');
    div.className = 'chunk-card';
    div.innerHTML = `
        <div class="chunk-id">${chunk.id}</div>
        <div class="chunk-text">${chunk.text}</div>
        <div style="margin-top: 1rem; font-size: 0.75rem; color: var(--text-secondary);">
            <i class="fas fa-link"></i> Overlap: ${chunk.overlap} chars
        </div>
    `;
    return div;
}

// Chat Logic
const sendBtn = document.getElementById('sendBtn');
const userInput = document.getElementById('userInput');
const chatMessages = document.getElementById('chatMessages');

sendBtn.onclick = handleChat;
userInput.onkeypress = (e) => { if (e.key === 'Enter') handleChat(); };

async function handleChat() {
    const query = userInput.value.trim();
    if (!query) return;
    
    // Add User Message
    addMessage(query, 'user');
    userInput.value = '';
    
    // Show Thinking State
    const botMsgDiv = addMessage('<div class="loader"></div> Thinking...', 'bot');
    
    try {
        const response = await fetch('/api/query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query })
        });
        const data = await response.json();
        
        // Update Bot Message with answer and pipeline info
        botMsgDiv.querySelector('.message-bubble').innerHTML = `
            <div>${data.answer}</div>
            <div class="pipeline-steps">
                <div class="step-badge active">Retrieved: ${data.initial_retrieval_count}</div>
                <div class="step-badge active">Re-ranked: ${data.reranked_count}</div>
                <div class="step-badge" onclick="showPipelineDetails('${JSON.stringify(data).replace(/'/g, "&apos;")}')" style="cursor:pointer; background: #e0e7ff; color: #4338ca;">View Details</div>
            </div>
        `;
    } catch (err) {
        botMsgDiv.querySelector('.message-bubble').innerText = "Error processing your request.";
    }
}

function addMessage(text, side) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${side}`;
    msgDiv.innerHTML = `
        <div class="message-avatar">${side === 'user' ? 'U' : 'AI'}</div>
        <div class="message-bubble">${text}</div>
    `;
    chatMessages.appendChild(msgDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    return msgDiv;
}

// Drawer Logic
function showPipelineDetails(dataStr) {
    const data = JSON.parse(dataStr);
    const drawer = document.getElementById('pipelineDrawer');
    const content = document.getElementById('pipelineContent');
    
    drawer.style.display = 'block';
    
    content.innerHTML = `
        <div style="margin-bottom: 1.5rem;">
            <h4 style="margin-bottom: 0.5rem;">Stage 1: Retrieval (Dense)</h4>
            <p style="font-size: 0.875rem;">Fetched top ${data.initial_retrieval_count} results from ChromaDB using <b>nomic-embed-text</b>.</p>
        </div>
        <div style="margin-bottom: 1.5rem;">
            <h4 style="margin-bottom: 0.5rem;">Stage 2: Re-ranking</h4>
            <p style="font-size: 0.875rem;">Re-sorted all fetched chunks using <b>BGE-Reranker-v2-m3</b>.</p>
            <div style="margin-top: 1rem;">
                ${data.reranked_pipeline.map((c, i) => `
                    <div style="padding: 0.75rem; border: 1px solid var(--border-color); border-radius: 8px; margin-bottom: 0.5rem; font-size: 0.75rem;">
                        <div style="display: flex; justify-content: space-between; font-weight: 600; color: var(--accent-color);">
                            <span>Rank ${i+1}</span>
                            <span>Score: ${c.rerank_score.toFixed(4)}</span>
                        </div>
                        <div style="margin-top: 0.25rem;">${c.text.substring(0, 100)}...</div>
                    </div>
                `).join('')}
            </div>
        </div>
    `;
}

function closeDrawer() {
    document.getElementById('pipelineDrawer').style.display = 'none';
}
