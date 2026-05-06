import { useState, useEffect } from 'react';
import { FileText, Download, Check } from 'lucide-react';

export default function TestPlanView() {
  const [generating, setGenerating] = useState(true);

  useEffect(() => {
    // Simulate LLM Generation Delay
    const timer = setTimeout(() => {
      setGenerating(false);
    }, 2500);
    return () => clearTimeout(timer);
  }, []);

  if (generating) {
    return (
      <div className="card glass-panel" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', minHeight: '400px', textAlign: 'center' }}>
        <div className="loader" style={{ 
          border: '4px solid #f3f3f3', borderTop: '4px solid #4361ee', 
          borderRadius: '50%', width: '40px', height: '40px', animation: 'spin 1s linear infinite', marginBottom: '24px' 
        }}>
          <style>{`@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }`}</style>
        </div>
        <h2 className="card-title">Synthesizing Test Plan...</h2>
        <p className="card-subtitle">The LLM is currently analyzing Jira VWOAPP-1234 against the Test Plan Template.</p>
      </div>
    );
  }

  return (
    <div className="card glass-panel" style={{ minHeight: '600px' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: '24px', borderBottom: '1px solid #e2e8f0', paddingBottom: '24px' }}>
        <div>
          <h2 className="card-title" style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <FileText size={24} color="#4361ee" /> Generated Test Plan
          </h2>
          <p className="card-subtitle" style={{ margin: 0 }}>VWOAPP-1234_Test_Plan.docx (Generated via Ollama)</p>
        </div>
        <button className="btn-outline">
          <Download size={16} /> Export to Word (.docx)
        </button>
      </div>

      <div style={{ background: '#fff', border: '1px solid #e2e8f0', padding: '40px', borderRadius: '8px', lineHeight: '1.7', color: '#334155' }}>
        <h1 style={{ fontSize: '24px', borderBottom: '2px solid #e2e8f0', paddingBottom: '12px', marginBottom: '24px' }}>
          Test Plan: Sprint 15 - SSO Okta Integration
        </h1>
        
        <h3 style={{ marginTop: '24px', color: '#0f172a' }}>1. Introduction</h3>
        <p>This test plan covers the strategy, scope, and execution steps for validating the Okta SSO integration feature defined in VWOAPP-1234.</p>

        <h3 style={{ marginTop: '24px', color: '#0f172a' }}>2. Scope of Testing</h3>
        <ul style={{ paddingLeft: '24px', marginBottom: '16px' }}>
          <li><strong>In Scope:</strong> User login flow via Okta widget, handling expired tokens, creation of JIT users.</li>
          <li><strong>Out of Scope:</strong> Other IdP providers (e.g. PingIdentity), standard password rotation scenarios.</li>
        </ul>

        <h3 style={{ marginTop: '24px', color: '#0f172a' }}>3. Test Scenarios</h3>
        <table style={{ width: '100%', borderCollapse: 'collapse', marginTop: '12px', textAlign: 'left' }}>
          <thead>
            <tr style={{ background: '#f8fafc', borderBottom: '1px solid #e2e8f0' }}>
              <th style={{ padding: '12px', border: '1px solid #e2e8f0' }}>ID</th>
              <th style={{ padding: '12px', border: '1px solid #e2e8f0' }}>Scenario Description</th>
              <th style={{ padding: '12px', border: '1px solid #e2e8f0' }}>Type</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>TC-01</td>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>Verify successful login via Okta SSO button for registered users.</td>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>Functional</td>
            </tr>
            <tr>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>TC-02</td>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>Verify JIT (Just-in-Time) provisioning creates a new user profile on first login.</td>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>Functional</td>
            </tr>
            <tr>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>TC-03</td>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>Verify system rejects inactive or suspended Okta users gracefully.</td>
              <td style={{ padding: '12px', border: '1px solid #e2e8f0' }}>Security</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  );
}
