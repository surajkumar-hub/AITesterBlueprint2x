import { useState, useEffect } from 'react';
import { History, LayoutDashboard, Settings, Target, BookOpen, Fingerprint, Sun, Moon } from 'lucide-react';
import SetupView from './components/SetupView';
import FetchIssuesView from './components/FetchIssuesView';
import ReviewView from './components/ReviewView';
import TestPlanView from './components/TestPlanView';

export default function App() {
  const [activeStep, setActiveStep] = useState(1);
  const [theme, setTheme] = useState<'light' | 'dark'>('light');

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(theme === 'light' ? 'dark' : 'light');
  };

  const steps = [
    { id: 1, label: '1. Setup' },
    { id: 2, label: '2. Fetch Issues' },
    { id: 3, label: '3. Review' },
    { id: 4, label: '4. Test Plan' },
  ];

  return (
    <div className="layout-container">
      {/* Sidebar */}
      <div className="sidebar">
        <div className="sidebar-header">
          <div style={{ background: '#4361ee', padding: '8px', borderRadius: '8px' }}>
            <Fingerprint size={24} color="white" />
          </div>
          <div className="sidebar-brand">
            <div>TestingBuddy AI</div>
            <div style={{ fontSize: '0.75rem', fontWeight: 400, color: '#94a3b8' }}>Testing Platform</div>
          </div>
        </div>
        <div className="sidebar-nav">
          <div style={{ fontSize: '0.75rem', fontWeight: 600, color: '#64748b', marginBottom: '12px', textTransform: 'uppercase' }}>Main</div>
          <div className="nav-item"><LayoutDashboard size={18} /> Dashboard</div>
          <div className="nav-item"><BookOpen size={18} /> Curriculum</div>
          <div className="nav-item"><Settings size={18} /> Settings</div>
          
          <div style={{ fontSize: '0.75rem', fontWeight: 600, color: '#64748b', marginBottom: '12px', marginTop: '24px', textTransform: 'uppercase' }}>Planning & Strategy</div>
          <div className="nav-item active"><Target size={18} /> Intelligent Test Planning Agent</div>
          <div className="nav-item"><BookOpen size={18} /> Test Strategy Builder</div>
        </div>
        <div style={{ padding: '24px', borderTop: '1px solid rgba(255, 255, 255, 0.1)' }}>
           <button onClick={toggleTheme} className="btn-outline" style={{ width: '100%', justifyContent: 'center', borderColor: 'rgba(255,255,255,0.2)', color: '#f1f5f9' }}>
              {theme === 'light' ? <Moon size={16} /> : <Sun size={16} />} 
              {theme === 'light' ? 'Dark Mode' : 'Light Mode'}
           </button>
        </div>
      </div>

      {/* Main Content */}
      <div className="main-content">
        <div className="page-header">
          <div>
            <div className="page-title">
              <div style={{ background: 'rgba(67, 97, 238, 0.1)', padding: '12px', borderRadius: '12px', color: '#4361ee' }}>
                <Target size={28} />
              </div>
              <div>
                Intelligent Test Planning Agent
                <div className="page-description">Generate comprehensive test plans from Jira requirements using AI</div>
              </div>
            </div>
          </div>
          <button className="btn-outline">
            <History size={16} /> View History
          </button>
        </div>

        {/* Stepper */}
        <div className="stepper">
          {steps.map(step => (
            <div 
              key={step.id} 
              className={`step ${activeStep === step.id ? 'active' : ''}`}
              onClick={() => setActiveStep(step.id)}
            >
              {step.label}
            </div>
          ))}
        </div>

        {/* Dynamic Views */}
        {activeStep === 1 && <SetupView onNext={() => setActiveStep(2)} />}
        {activeStep === 2 && <FetchIssuesView onNext={() => setActiveStep(3)} />}
        {activeStep === 3 && <ReviewView onNext={() => setActiveStep(4)} />}
        {activeStep === 4 && <TestPlanView />}
      </div>
    </div>
  );
}
