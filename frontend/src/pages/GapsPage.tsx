/* Gaps Page — Diagnosis Gap Detection */
import { useState, useEffect } from 'react';
import { gaps } from '../lib/api';
import type { DiagnosisGap } from '../types';

const SEVERITY_COLORS: Record<string, string> = {
    critical: 'badge-danger',
    high: 'badge-warning',
    medium: 'badge-info',
    low: 'badge-success',
};

const STATUS_OPTIONS = ['new', 'acknowledged', 'resolved', 'dismissed'];

export default function GapsPage() {
    const [items, setItems] = useState<DiagnosisGap[]>([]);
    const [isLoading, setIsLoading] = useState(true);
    const [filter, setFilter] = useState('');

    useEffect(() => { load(); }, [filter]);

    const load = async () => {
        setIsLoading(true);
        try { setItems(await gaps.list(filter || undefined)); } catch { /* empty */ }
        setIsLoading(false);
    };

    const handleStatusChange = async (id: string, status: string) => {
        try { await gaps.updateStatus(id, status); load(); } catch { /* empty */ }
    };

    return (
        <div style={{ padding: '2rem', maxWidth: '56rem', margin: '0 auto' }} className="animate-fade-in">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
                <h2 style={{ fontSize: '1.5rem', fontWeight: 700 }}>🔍 Diagnosis Gaps</h2>
                <select className="input" style={{ width: 'auto' }} value={filter} onChange={(e) => setFilter(e.target.value)}>
                    <option value="">All Statuses</option>
                    {STATUS_OPTIONS.map((s) => <option key={s} value={s}>{s}</option>)}
                </select>
            </div>

            {isLoading ? (
                <div style={{ display: 'flex', justifyContent: 'center', padding: '2rem' }}><div className="spinner" /></div>
            ) : items.length === 0 ? (
                <div className="card" style={{ textAlign: 'center', padding: '3rem', color: 'var(--color-surface-400)' }}>
                    <p style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>✅</p>
                    <p>No diagnosis gaps detected. Your health records look complete!</p>
                </div>
            ) : (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                    {items.map((gap) => (
                        <div key={gap.id} className="card">
                            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                                <div>
                                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', marginBottom: '0.375rem' }}>
                                        <h3 style={{ fontWeight: 600 }}>{gap.title}</h3>
                                        <span className={`badge ${SEVERITY_COLORS[gap.severity] || 'badge-info'}`}>{gap.severity}</span>
                                        <span className="badge badge-primary">{gap.gap_type}</span>
                                    </div>
                                    {gap.description && (
                                        <p style={{ fontSize: '0.875rem', color: 'var(--color-surface-600)', marginBottom: '0.5rem' }}>{gap.description}</p>
                                    )}
                                    {gap.recommended_action && (
                                        <p style={{ fontSize: '0.8125rem', color: 'var(--color-primary-600)' }}>
                                            💡 <strong>Action:</strong> {gap.recommended_action}
                                        </p>
                                    )}
                                </div>
                                <select
                                    className="input"
                                    style={{ width: 'auto', fontSize: '0.8125rem' }}
                                    value={gap.status}
                                    onChange={(e) => handleStatusChange(gap.id, e.target.value)}
                                >
                                    {STATUS_OPTIONS.map((s) => <option key={s} value={s}>{s}</option>)}
                                </select>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
