/* Dashboard Page — main app layout with sub-routing */
import { useEffect } from 'react';
import { Routes, Route } from 'react-router-dom';
import Sidebar from '../components/layout/Sidebar';
import ChatView from '../components/chat/ChatView';
import HealthProfilePage from './HealthProfilePage';
import MedicationsPage from './MedicationsPage';
import AppointmentsPage from './AppointmentsPage';
import ScreeningsPage from './ScreeningsPage';
import GapsPage from './GapsPage';
import { useChatStore } from '../stores/chatStore';

export default function DashboardPage() {
    const { loadConversations } = useChatStore();

    useEffect(() => {
        loadConversations();
    }, [loadConversations]);

    return (
        <div style={{ display: 'flex', height: '100dvh' }}>
            <Sidebar />
            <main style={{ flex: 1, display: 'flex', flexDirection: 'column', background: 'var(--color-surface-50)', overflow: 'hidden' }}>
                <Routes>
                    <Route path="/" element={<ChatView />} />
                    <Route path="/profile" element={<div style={{ flex: 1, overflowY: 'auto' }}><HealthProfilePage /></div>} />
                    <Route path="/medications" element={<div style={{ flex: 1, overflowY: 'auto' }}><MedicationsPage /></div>} />
                    <Route path="/appointments" element={<div style={{ flex: 1, overflowY: 'auto' }}><AppointmentsPage /></div>} />
                    <Route path="/screenings" element={<div style={{ flex: 1, overflowY: 'auto' }}><ScreeningsPage /></div>} />
                    <Route path="/gaps" element={<div style={{ flex: 1, overflowY: 'auto' }}><GapsPage /></div>} />
                </Routes>
            </main>
        </div>
    );
}
