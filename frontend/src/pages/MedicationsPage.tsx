/* Medications Page */
import { useState, useEffect } from 'react';
import { medications } from '../lib/api';
import type { Medication } from '../types';

export default function MedicationsPage() {
    const [meds, setMeds] = useState<Medication[]>([]);
    const [isLoading, setIsLoading] = useState(true);
    const [showForm, setShowForm] = useState(false);
    const [activeOnly, setActiveOnly] = useState(false);
    const [form, setForm] = useState({ name: '', dosage: '', frequency: '', prescribing_reason: '', start_date: '' });

    useEffect(() => { loadMeds(); }, [activeOnly]);

    const loadMeds = async () => {
        setIsLoading(true);
        try { setMeds(await medications.list(activeOnly)); } catch { /* empty */ }
        setIsLoading(false);
    };

    const handleAdd = async () => {
        try {
            await medications.create(form);
            setForm({ name: '', dosage: '', frequency: '', prescribing_reason: '', start_date: '' });
            setShowForm(false);
            loadMeds();
        } catch { /* empty */ }
    };

    const handleDelete = async (id: string) => {
        try { await medications.delete(id); loadMeds(); } catch { /* empty */ }
    };

    return (
        <div style={{ padding: '2rem', maxWidth: '56rem', margin: '0 auto' }} className="animate-fade-in">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
                <h2 style={{ fontSize: '1.5rem', fontWeight: 700 }}>💊 Medications</h2>
                <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
                    <label style={{ display: 'flex', alignItems: 'center', gap: '0.375rem', fontSize: '0.8125rem', color: 'var(--color-surface-500)', cursor: 'pointer' }}>
                        <input type="checkbox" checked={activeOnly} onChange={(e) => setActiveOnly(e.target.checked)} />
                        Active only
                    </label>
                    <button className="btn btn-primary" onClick={() => setShowForm(!showForm)}>+ Add</button>
                </div>
            </div>

            {/* Add form */}
            {showForm && (
                <div className="card animate-slide-up" style={{ marginBottom: '1rem' }}>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.75rem' }}>
                        <input className="input" placeholder="Medication name *" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} />
                        <input className="input" placeholder="Dosage (e.g., 10mg)" value={form.dosage} onChange={(e) => setForm({ ...form, dosage: e.target.value })} />
                        <input className="input" placeholder="Frequency (e.g., twice daily)" value={form.frequency} onChange={(e) => setForm({ ...form, frequency: e.target.value })} />
                        <input className="input" placeholder="Reason" value={form.prescribing_reason} onChange={(e) => setForm({ ...form, prescribing_reason: e.target.value })} />
                        <input className="input" type="date" value={form.start_date} onChange={(e) => setForm({ ...form, start_date: e.target.value })} />
                    </div>
                    <div style={{ display: 'flex', gap: '0.5rem', marginTop: '0.75rem', justifyContent: 'flex-end' }}>
                        <button className="btn btn-secondary" onClick={() => setShowForm(false)}>Cancel</button>
                        <button className="btn btn-primary" onClick={handleAdd} disabled={!form.name}>Save</button>
                    </div>
                </div>
            )}

            {isLoading ? (
                <div style={{ display: 'flex', justifyContent: 'center', padding: '2rem' }}><div className="spinner" /></div>
            ) : meds.length === 0 ? (
                <div className="card" style={{ textAlign: 'center', padding: '3rem', color: 'var(--color-surface-400)' }}>
                    <p style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>💊</p>
                    <p>No medications recorded. Click "+ Add" to start.</p>
                </div>
            ) : (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                    {meds.map((med) => (
                        <div key={med.id} className="card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                            <div>
                                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                                    <h3 style={{ fontWeight: 600 }}>{med.name}</h3>
                                    <span className={`badge ${med.is_active ? 'badge-success' : 'badge-warning'}`}>
                                        {med.is_active ? 'Active' : 'Inactive'}
                                    </span>
                                </div>
                                <p style={{ fontSize: '0.8125rem', color: 'var(--color-surface-500)', marginTop: '0.25rem' }}>
                                    {[med.dosage, med.frequency, med.prescribing_reason].filter(Boolean).join(' · ') || 'No details'}
                                </p>
                            </div>
                            <button className="btn btn-ghost btn-sm" onClick={() => handleDelete(med.id)} style={{ color: 'var(--color-danger)' }}>🗑️</button>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
