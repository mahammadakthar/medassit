/* Screenings Page */
import { useState, useEffect } from 'react';
import { screenings } from '../lib/api';
import type { Screening } from '../types';

const STATUS_COLORS: Record<string, string> = {
    on_track: 'badge-success',
    due_soon: 'badge-warning',
    overdue: 'badge-danger',
    completed: 'badge-info',
};

export default function ScreeningsPage() {
    const [items, setItems] = useState<Screening[]>([]);
    const [isLoading, setIsLoading] = useState(true);
    const [showForm, setShowForm] = useState(false);
    const [form, setForm] = useState({ screening_name: '', recommended_frequency: '', next_due: '', guideline_source: '' });

    useEffect(() => { load(); }, []);

    const load = async () => {
        setIsLoading(true);
        try { setItems(await screenings.list()); } catch { /* empty */ }
        setIsLoading(false);
    };

    const handleAdd = async () => {
        try {
            await screenings.create(form);
            setForm({ screening_name: '', recommended_frequency: '', next_due: '', guideline_source: '' });
            setShowForm(false);
            load();
        } catch { /* empty */ }
    };

    const handleDelete = async (id: string) => {
        try { await screenings.delete(id); load(); } catch { /* empty */ }
    };

    return (
        <div style={{ padding: '2rem', maxWidth: '56rem', margin: '0 auto' }} className="animate-fade-in">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
                <h2 style={{ fontSize: '1.5rem', fontWeight: 700 }}>🔬 Screenings</h2>
                <button className="btn btn-primary" onClick={() => setShowForm(!showForm)}>+ Add Screening</button>
            </div>

            {showForm && (
                <div className="card animate-slide-up" style={{ marginBottom: '1rem' }}>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.75rem' }}>
                        <input className="input" placeholder="Screening name *" value={form.screening_name} onChange={(e) => setForm({ ...form, screening_name: e.target.value })} />
                        <input className="input" placeholder="Frequency (e.g., Annual)" value={form.recommended_frequency} onChange={(e) => setForm({ ...form, recommended_frequency: e.target.value })} />
                        <input className="input" type="date" placeholder="Next due" value={form.next_due} onChange={(e) => setForm({ ...form, next_due: e.target.value })} />
                        <input className="input" placeholder="Guideline source (e.g., USPSTF)" value={form.guideline_source} onChange={(e) => setForm({ ...form, guideline_source: e.target.value })} />
                    </div>
                    <div style={{ display: 'flex', gap: '0.5rem', marginTop: '0.75rem', justifyContent: 'flex-end' }}>
                        <button className="btn btn-secondary" onClick={() => setShowForm(false)}>Cancel</button>
                        <button className="btn btn-primary" onClick={handleAdd} disabled={!form.screening_name}>Save</button>
                    </div>
                </div>
            )}

            {isLoading ? (
                <div style={{ display: 'flex', justifyContent: 'center', padding: '2rem' }}><div className="spinner" /></div>
            ) : items.length === 0 ? (
                <div className="card" style={{ textAlign: 'center', padding: '3rem', color: 'var(--color-surface-400)' }}>
                    <p style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>🔬</p>
                    <p>No screenings tracked. Click "+ Add Screening" to start.</p>
                </div>
            ) : (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                    {items.map((s) => (
                        <div key={s.id} className="card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                            <div>
                                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                                    <h3 style={{ fontWeight: 600 }}>{s.screening_name}</h3>
                                    <span className={`badge ${STATUS_COLORS[s.status] || 'badge-info'}`}>{s.status.replace('_', ' ')}</span>
                                </div>
                                <p style={{ fontSize: '0.8125rem', color: 'var(--color-surface-500)', marginTop: '0.25rem' }}>
                                    {[s.recommended_frequency, s.guideline_source, s.next_due ? `Due: ${s.next_due}` : null].filter(Boolean).join(' · ') || 'No details'}
                                </p>
                            </div>
                            <button className="btn btn-ghost btn-sm" onClick={() => handleDelete(s.id)} style={{ color: 'var(--color-danger)' }}>🗑️</button>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
