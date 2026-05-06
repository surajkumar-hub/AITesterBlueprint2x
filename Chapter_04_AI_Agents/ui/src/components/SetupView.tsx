import { useState } from 'react';
import { Database, Server, CheckCircle2, Plus, ArrowLeft } from 'lucide-react';

export default function SetupView({ onNext }: { onNext: () => void }) {
  // Navigation states within Setup: 'llm-list', 'llm-add', 'jira-list', 'jira-add'
  const [setupStep, setSetupStep] = useState<'llm-list' | 'llm-add' | 'jira-list' | 'jira-add' | 'complete'>('llm-list');
  
  const [llmConnected, setLlmConnected] = useState(false);
  const [jiraConnected, setJiraConnected] = useState(false);

  // --- LLM Setup Screens ---
  if (setupStep === 'llm-list') {
    return (
      <div className="card glass-panel">
        <h2 className="card-title" style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
          <Server size={20} color="#8b5cf6" /> Configure LLM Engine
        </h2>
        <p className="card-subtitle">Connect to an AI Provider (Ollama, Groq, or Grok) to synthesis your test plans.</p>

        {llmConnected ? (
          <div className="connection-box connected">
            <div>
              <div style={{ fontWeight: 600 }}>Local Ollama Engine</div>
              <div style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>http://localhost:11434 (llama3)</div>
            </div>
            <span className="status success"><CheckCircle2 size={16} /> Connected</span>
          </div>
        ) : (
          <div style={{ textAlign: 'center', padding: '40px 0', border: '2px dashed var(--border-color)', borderRadius: '12px', marginBottom: '24px' }}>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '16px' }}>No LLM is connected yet.</p>
            <button className="btn-outline" style={{ margin: '0 auto' }} onClick={() => setSetupStep('llm-add')}>
              <Plus size={16} /> Add LLM Connection
            </button>
          </div>
        )}

        <button 
          className="btn-primary" 
          disabled={!llmConnected}
          style={{ opacity: llmConnected ? 1 : 0.5 }}
          onClick={() => setSetupStep('jira-list')}
        >
          Next: Setup Jira
        </button>
      </div>
    );
  }

  if (setupStep === 'llm-add') {
    return (
      <div className="card glass-panel">
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '24px' }}>
          <button className="btn-outline" onClick={() => setSetupStep('llm-list')} style={{ padding: '8px' }}>
            <ArrowLeft size={16} />
          </button>
          <h2 className="card-title" style={{ margin: 0 }}>Add LLM Connection</h2>
        </div>

        <div className="form-group">
          <label className="form-label">LLM Provider</label>
          <select className="form-control">
            <option>Local Ollama</option>
            <option>Groq</option>
            <option>Grok (xAI)</option>
          </select>
        </div>

        <div className="form-group">
          <label className="form-label">Endpoint URL</label>
          <input type="text" className="form-control" defaultValue="http://localhost:11434" />
        </div>

        <button className="btn-primary" onClick={() => { setLlmConnected(true); setSetupStep('llm-list'); }}>
          Save & Connect
        </button>
      </div>
    );
  }

  // --- Jira Setup Screens ---
  if (setupStep === 'jira-list') {
    return (
      <div className="card glass-panel">
        <h2 className="card-title" style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
          <Database size={20} color="#4361ee" /> Configure Jira Connection
        </h2>
        <p className="card-subtitle">Connect to your Jira instance to fetch user stories.</p>

        {jiraConnected ? (
          <div className="connection-box connected">
            <div>
              <div style={{ fontWeight: 600 }}>VWO Production</div>
              <div style={{ fontSize: '0.85rem', color: 'var(--text-secondary)' }}>https://bugzz.atlassian.net</div>
            </div>
            <span className="status success"><CheckCircle2 size={16} /> Connected</span>
          </div>
        ) : (
          <div style={{ textAlign: 'center', padding: '40px 0', border: '2px dashed var(--border-color)', borderRadius: '12px', marginBottom: '24px' }}>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '16px' }}>No Jira workspace connected.</p>
            <button className="btn-outline" style={{ margin: '0 auto' }} onClick={() => setSetupStep('jira-add')}>
              <Plus size={16} /> Add Jira Connection
            </button>
          </div>
        )}

        <div style={{ display: 'flex', gap: '16px', marginTop: '24px' }}>
          <button className="btn-outline" onClick={() => setSetupStep('llm-list')}>Back</button>
          <button 
            className="btn-primary" 
            disabled={!jiraConnected}
            style={{ opacity: jiraConnected ? 1 : 0.5 }}
            onClick={onNext}
          >
            Continue to Fetch Issues
          </button>
        </div>
      </div>
    );
  }

  if (setupStep === 'jira-add') {
     return (
      <div className="card glass-panel">
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '24px' }}>
          <button className="btn-outline" onClick={() => setSetupStep('jira-list')} style={{ padding: '8px' }}>
            <ArrowLeft size={16} />
          </button>
          <h2 className="card-title" style={{ margin: 0 }}>Add Jira Connection</h2>
        </div>

        <div className="form-group">
          <label className="form-label">Connection Name</label>
          <input type="text" className="form-control" placeholder="e.g., VWO Production" />
        </div>
        
        <div className="form-group">
          <label className="form-label">Jira URL</label>
          <input type="text" className="form-control" placeholder="https://yourcompany.atlassian.net" />
        </div>

        <div className="form-group">
          <label className="form-label">API Token</label>
          <input type="password" className="form-control" placeholder="Your Jira API token" />
        </div>

        <button className="btn-primary" onClick={() => { setJiraConnected(true); setSetupStep('jira-list'); }}>
          Save & Connect
        </button>
      </div>
    );
  }

  return null;
}
