import { RefreshCw, FileText } from 'lucide-react';

export default function ReviewView({ onNext }: { onNext: () => void }) {
  return (
    <div>
      <div className="card glass-panel" style={{ padding: '16px 24px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '0.95rem', fontWeight: 500 }}>
          <div style={{ width: '16px', height: '16px', borderRadius: '50%', border: '2px solid #ccc', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <div style={{ width: '6px', height: '6px', borderRadius: '50%', background: '#ccc' }}></div>
          </div>
          VWO (https://bugzz.atlassian.net)
        </div>
        <button className="btn-outline" style={{ border: 'none', padding: 0 }}>
          <RefreshCw size={16} /> Refresh Issues
        </button>
      </div>

      <div className="card glass-panel">
        <h2 className="card-title">Additional Context & Notes</h2>
        <p className="card-subtitle">Add any additional context, special requirements, or constraints</p>
        
        <textarea 
          className="form-control" 
          placeholder="Add any additional context about the testing approach, special requirements, constraints, team structure, or specific areas of focus..."
        ></textarea>
      </div>

      <div className="card glass-panel">
        <h2 className="card-title">Review Jira Issues (1)</h2>
        <p className="card-subtitle">Issues that will be used to generate the test plan</p>
        
        <div style={{ border: '1px solid #e2e8f0', borderRadius: '8px', padding: '16px', marginBottom: '24px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '8px' }}>
            <span style={{ fontWeight: 600, color: '#4361ee' }}>VWOAPP-1234</span>
            <span style={{ fontSize: '0.8rem', background: '#dcfce7', color: '#166534', padding: '2px 8px', borderRadius: '12px', fontWeight: 600 }}>In Progress</span>
          </div>
          <div style={{ fontWeight: 500, marginBottom: '8px' }}>Implement SSO Login using Okta</div>
          <div style={{ fontSize: '0.9rem', color: '#64748b' }}>As an enterprise admin, I want to allow my users to login using Okta so that they don't have to manage separate passwords.</div>
        </div>

        <button className="btn-primary" onClick={onNext}>
          <FileText size={18} /> Generate Test Plan
        </button>
      </div>
    </div>
  );
}
