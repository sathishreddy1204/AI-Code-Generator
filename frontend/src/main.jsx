import React, { useState } from 'react';
import ReactDOM from 'react-dom/client';
import { BrowserRouter, NavLink, Navigate, Route, Routes } from 'react-router-dom';
import './styles.css';

const projectOptions = [
  'AI CRM dashboard',
  'Customer portal',
  'Inventory management',
  'Analytics workspace',
];

const generationOptions = [
  { name: 'React UI', status: 'Ready', percent: 96 },
  { name: 'FastAPI APIs', status: 'Ready', percent: 94 },
  { name: 'Database Scripts', status: 'Draft', percent: 76 },
  { name: 'Unit Tests', status: 'Draft', percent: 72 },
  { name: 'API Docs', status: 'Scheduled', percent: 58 },
];

function LoginPage() {
  const [email, setEmail] = useState('admin@aicode.ai');
  const [password, setPassword] = useState('••••••••');

  return (
    <div className="auth-page">
      <div className="auth-card">
        <div className="brand-block">
          <span className="brand-pill">AI Studio</span>
          <h1>User Login</h1>
          <p>Continue to your AI code generation workspace.</p>
        </div>

        <form className="auth-form">
          <label>
            Email address
            <input value={email} onChange={(e) => setEmail(e.target.value)} type="email" />
          </label>

          <label>
            Password
            <input value={password} onChange={(e) => setPassword(e.target.value)} type="password" />
          </label>

          <div className="row between">
            <label className="checkbox-row">
              <input type="checkbox" defaultChecked />
              Remember me
            </label>
            <a href="#">Forgot password?</a>
          </div>

          <NavLink to="/home" className="primary-btn">
            Sign In
          </NavLink>

          <div className="divider"><span>or</span></div>

          <button type="button" className="secondary-btn">
            Continue with Google
          </button>
        </form>
      </div>
    </div>
  );
}

function AppLayout({ children }) {
  return (
    <div className="shell">
      <aside className="sidebar">
        <div className="logo-row">
          <div className="logo-mark">AI</div>
          <div>
            <strong>CodeForge</strong>
            <small>Agent Console</small>
          </div>
        </div>

        <nav className="nav-menu">
          <NavLink to="/home">Agent Home</NavLink>
          <NavLink to="/new-project">New Project</NavLink>
          <NavLink to="/requirements">Requirements</NavLink>
          <NavLink to="/dashboard">Code Dashboard</NavLink>
        </nav>

        <div className="sidebar-card">
          <span className="mini-label">Workspace</span>
          <h4>alpha-ops</h4>
          <p>7 files synced</p>
        </div>
      </aside>

      <main className="content-area">{children}</main>
    </div>
  );
}

function HomePage() {
  return (
    <AppLayout>
      <div className="page-header">
        <div>
          <span className="eyebrow">AI Code Generator Agent</span>
          <h2>Agent Home</h2>
        </div>
        <NavLink to="/new-project" className="primary-btn small">New Project</NavLink>
      </div>

      <div className="metrics-grid">
        <div className="metric-card accent">
          <span>Active Projects</span>
          <strong>12</strong>
          <small>+3 this week</small>
        </div>
        <div className="metric-card">
          <span>Code Generated</span>
          <strong>4.8k</strong>
          <small>LOC</small>
        </div>
        <div className="metric-card">
          <span>Test Coverage</span>
          <strong>92%</strong>
          <small>Baseline</small>
        </div>
      </div>

      <div className="two-column-grid">
        <section className="panel-card">
          <div className="panel-header">
            <h3>Recommended next steps</h3>
          </div>
          <ul className="action-list">
            <li><span>1</span> Create a new project from a product brief.</li>
            <li><span>2</span> Upload architecture notes and user stories.</li>
            <li><span>3</span> Review generated React, API, and test files.</li>
          </ul>
        </section>

        <section className="panel-card">
          <div className="panel-header">
            <h3>Recent generation runs</h3>
          </div>
          <div className="run-list">
            <div>
              <strong>CRM dashboard</strong>
              <small>2 hours ago</small>
            </div>
            <div>
              <strong>Billing intake</strong>
              <small>Yesterday</small>
            </div>
            <div>
              <strong>Inventory API</strong>
              <small>3 days ago</small>
            </div>
          </div>
        </section>
      </div>
    </AppLayout>
  );
}

function ProjectFormPage() {
  const [projectName, setProjectName] = useState('NovaOps Portal');
  const [projectType, setProjectType] = useState('SaaS application');
  const [stack, setStack] = useState(['React', 'FastAPI', 'PostgreSQL']);

  const toggleStack = (item) => {
    setStack((current) =>
      current.includes(item) ? current.filter((value) => value !== item) : [...current, item]
    );
  };

  return (
    <AppLayout>
      <div className="page-header">
        <div>
          <span className="eyebrow">Project Setup</span>
          <h2>Create a new project</h2>
        </div>
      </div>

      <section className="panel-card form-card">
        <div className="field-grid">
          <label>
            Project name
            <input value={projectName} onChange={(e) => setProjectName(e.target.value)} />
          </label>

          <label>
            Project type
            <select value={projectType} onChange={(e) => setProjectType(e.target.value)}>
              <option>SaaS application</option>
              <option>Internal business tool</option>
              <option>AI assistant</option>
              <option>API platform</option>
            </select>
          </label>
        </div>

        <div className="stack-box">
          <span className="mini-label">Technology stack</span>
          <div className="chip-list">
            {['React', 'FastAPI', 'PostgreSQL', 'Tailwind', 'Redis', 'OpenAI'].map((item) => (
              <button
                key={item}
                type="button"
                className={stack.includes(item) ? 'chip active' : 'chip'}
                onClick={() => toggleStack(item)}
              >
                {item}
              </button>
            ))}
          </div>
        </div>

        <div className="project-preview">
          <div>
            <span className="mini-label">Selected</span>
            <h4>{projectName}</h4>
          </div>
          <div className="tags">
            {stack.map((item) => (
              <span key={item}>{item}</span>
            ))}
          </div>
        </div>

        <div className="button-row">
          <NavLink to="/requirements" className="primary-btn">Continue</NavLink>
          <button type="button" className="secondary-btn">Save draft</button>
        </div>
      </section>
    </AppLayout>
  );
}

function RequirementPage() {
  return (
    <AppLayout>
      <div className="page-header">
        <div>
          <span className="eyebrow">Requirements</span>
          <h2>Upload project inputs</h2>
        </div>
      </div>

      <section className="panel-card form-card">
        <div className="upload-grid">
          <label>
            User stories
            <textarea rows="6" defaultValue={'- Users can sign in securely\n- Admins can review project status\n- Team members can export reports'} />
          </label>

          <label>
            Architecture notes
            <textarea rows="6" defaultValue={'Microservice layout with React frontend, FastAPI API, PostgreSQL for persistence, and OpenAI integration for summarization.'} />
          </label>
        </div>

        <div className="upload-box">
          <span className="mini-label">Attached files</span>
          <div className="file-list">
            <span>user-stories.md</span>
            <span>architecture-diagram.pdf</span>
            <span>roadmap.xlsx</span>
          </div>
          <button type="button" className="secondary-btn">Upload documents</button>
        </div>

        <div className="button-row">
          <NavLink to="/dashboard" className="primary-btn">Generate plan</NavLink>
          <button type="button" className="secondary-btn">Review later</button>
        </div>
      </section>
    </AppLayout>
  );
}

function DashboardPage() {
  return (
    <AppLayout>
      <div className="page-header">
        <div>
          <span className="eyebrow">Code Generation</span>
          <h2>Generation Dashboard</h2>
        </div>
        <button type="button" className="primary-btn small">Generate all</button>
      </div>

      <section className="dashboard-grid">
        {generationOptions.map((item) => (
          <div key={item.name} className="generation-card">
            <div className="card-top">
              <h4>{item.name}</h4>
              <span className={item.status === 'Ready' ? 'status ready' : 'status'}>{item.status}</span>
            </div>
            <div className="progress-bar">
              <span style={{ width: `${item.percent}%` }} />
            </div>
            <small>{item.percent}% complete</small>
          </div>
        ))}
      </section>

      <section className="panel-card preview-card">
        <div className="panel-header">
          <h3>Generated structure</h3>
        </div>
        <div className="code-preview">
          <pre>{`src/
  components/
    Dashboard.jsx
    AuthForm.jsx
  api/
    authRoutes.py
    users.py
  tests/
    test_auth.py
`}</pre>
        </div>
      </section>
    </AppLayout>
  );
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Navigate to="/login" replace />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/home" element={<HomePage />} />
        <Route path="/new-project" element={<ProjectFormPage />} />
        <Route path="/requirements" element={<RequirementPage />} />
        <Route path="/dashboard" element={<DashboardPage />} />
      </Routes>
    </BrowserRouter>
  );
}

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
