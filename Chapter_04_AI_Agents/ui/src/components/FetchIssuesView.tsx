import { Download } from 'lucide-react';

export default function FetchIssuesView({ onNext }: { onNext: () => void }) {
  return (
    <div className="card glass-panel">
      <h2 className="card-title">Fetch Jira Requirements</h2>
      <p className="card-subtitle">Enter project details to fetch user stories and requirements</p>

      <div style={{ background: '#f8fafc', padding: '16px', borderRadius: '8px', marginBottom: '24px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div>
          <div style={{ fontSize: '0.85rem', color: '#64748b', fontWeight: 600 }}>Connected to:</div>
          <div style={{ fontWeight: 500 }}>VWO (https://bugzz.atlassian.net)</div>
        </div>
        <button style={{ background: 'transparent', border: 'none', fontWeight: 600, color: '#0f172a', cursor: 'pointer' }}>Change</button>
      </div>

      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
        <div className="form-group">
          <label className="form-label">Product Name</label>
          <input type="text" className="form-control" placeholder="e.g., App.vwo.com" />
        </div>
        <div className="form-group">
          <label className="form-label">Project Key *</label>
          <input type="text" className="form-control" placeholder="e.g., VWOAPP" />
        </div>
      </div>

      <div className="form-group">
        <label className="form-label">Sprint/Fix Version (Optional)</label>
        <input type="text" className="form-control" placeholder="e.g., Sprint 15 or leave empty for all open issues" />
      </div>

      <div className="form-group">
        <label className="form-label">Jira Issue ID (Optional)</label>
        <input type="text" className="form-control" placeholder="e.g., VWOAPP-1234. Specify to fetch a single story." />
      </div>

      <button className="btn-primary" onClick={onNext} style={{ marginTop: '24px' }}>
        <Download size={18} /> Fetch Jira Issues
      </button>
    </div>
  );
}
