/* Sidebar component with navigation */
import { useNavigate, useLocation } from 'react-router-dom';
import { useChatStore } from '../../stores/chatStore';
import { useAuthStore } from '../../stores/authStore';
import type { AgentType } from '../../types';

const AGENT_LABELS: Record<AgentType, { label: string; icon: string }> = {
    copilot: { label: 'Health Co-Pilot', icon: '🩺' },
    drug_optimization: { label: 'Drug Optimizer', icon: '💊' },
    pre_visit: { label: 'Pre-Visit Prep', icon: '📋' },
    gap_detector: { label: 'Gap Detector', icon: '🔍' },
    appointment_copilot: { label: 'Appt. Co-Pilot', icon: '📅' },
};

const NAV_ITEMS = [
    { path: '/', label: 'Chat', icon: '💬' },
    { path: '/profile', label: 'Health Profile', icon: '🫀' },
    { path: '/medications', label: 'Medications', icon: '💊' },
    { path: '/appointments', label: 'Appointments', icon: '📅' },
    { path: '/screenings', label: 'Screenings', icon: '🔬' },
    { path: '/gaps', label: 'Diagnosis Gaps', icon: '🔍' },
];

export default function Sidebar() {
    const { conversations, activeConversation, selectConversation, createConversation } = useChatStore();
    const { user, logout } = useAuthStore();
    const navigate = useNavigate();
    const location = useLocation();

    const handleNew = async (agentType: AgentType = 'copilot') => {
        navigate('/');
        await createConversation(undefined, agentType);
    };

    const handleNavClick = (path: string) => {
        navigate(path);
    };

    const isChat = location.pathname === '/';

    return (
        <aside className="sidebar">
            {/* Header */}
            <div style={{ padding: '1.25rem 1rem', borderBottom: '1px solid var(--color-surface-200)' }}>
                <h1 style={{ fontSize: '1.25rem', fontWeight: 700, cursor: 'pointer' }} onClick={() => navigate('/')}>
                    <span className="text-gradient">MedAssist</span>
                </h1>
                <p style={{ fontSize: '0.75rem', color: 'var(--color-surface-400)', marginTop: '0.25rem' }}>
                    AI Health Advocacy
                </p>
            </div>

            {/* Navigation */}
            <nav style={{ padding: '0.5rem 0', borderBottom: '1px solid var(--color-surface-200)' }}>
                {NAV_ITEMS.map((item) => (
                    <div
                        key={item.path}
                        className={`sidebar-item ${location.pathname === item.path ? 'active' : ''}`}
                        onClick={() => handleNavClick(item.path)}
                    >
                        <span>{item.icon}</span>
                        <span>{item.label}</span>
                    </div>
                ))}
            </nav>

            {/* Chat section — only show when on chat page */}
            {isChat && (
                <>
                    <div style={{ padding: '0.75rem' }}>
                        <button className="btn btn-primary" style={{ width: '100%' }} onClick={() => handleNew('copilot')}>
                            + New Conversation
                        </button>
                    </div>

                    <div style={{ padding: '0 0.75rem 0.5rem', display: 'flex', flexWrap: 'wrap', gap: '0.375rem' }}>
                        {(Object.keys(AGENT_LABELS) as AgentType[]).map((type) => (
                            <button
                                key={type}
                                className="btn btn-ghost btn-sm"
                                style={{ fontSize: '0.75rem' }}
                                onClick={() => handleNew(type)}
                                title={AGENT_LABELS[type].label}
                            >
                                {AGENT_LABELS[type].icon}
                            </button>
                        ))}
                    </div>

                    <nav style={{ flex: 1, overflowY: 'auto', padding: '0.25rem 0' }} className="scrollbar-hide">
                        {conversations.map((conv) => (
                            <div
                                key={conv.id}
                                className={`sidebar-item ${activeConversation?.id === conv.id ? 'active' : ''}`}
                                onClick={() => selectConversation(conv.id)}
                            >
                                <span>{AGENT_LABELS[conv.agent_type as AgentType]?.icon || '💬'}</span>
                                <span className="line-clamp-2" style={{ fontSize: '0.8125rem' }}>
                                    {conv.title || AGENT_LABELS[conv.agent_type as AgentType]?.label || 'Conversation'}
                                </span>
                            </div>
                        ))}
                        {conversations.length === 0 && (
                            <p style={{ textAlign: 'center', color: 'var(--color-surface-400)', fontSize: '0.8125rem', padding: '2rem 1rem' }}>
                                No conversations yet.
                            </p>
                        )}
                    </nav>
                </>
            )}

            {/* Spacer when not on chat */}
            {!isChat && <div style={{ flex: 1 }} />}

            {/* User section */}
            <div style={{ padding: '0.75rem 1rem', borderTop: '1px solid var(--color-surface-200)', display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                <div className="avatar avatar-sm">
                    {user?.display_name?.[0]?.toUpperCase() || '?'}
                </div>
                <div style={{ flex: 1, minWidth: 0 }}>
                    <p style={{ fontSize: '0.8125rem', fontWeight: 500, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                        {user?.display_name || 'User'}
                    </p>
                </div>
                <button className="btn btn-ghost btn-icon btn-sm" onClick={logout} title="Logout">
                    ⟶
                </button>
            </div>
        </aside>
    );
}
