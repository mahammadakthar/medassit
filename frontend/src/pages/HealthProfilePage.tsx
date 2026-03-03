/* Health Profile Page */
import { useState, useEffect } from 'react';
import { healthProfile } from '../lib/api';
import type { HealthProfile } from '../types';

export default function HealthProfilePage() {
    const [profile, setProfile] = useState<HealthProfile | null>(null);
    const [isLoading, setIsLoading] = useState(true);
    const [isEditing, setIsEditing] = useState(false);
    const [form, setForm] = useState({
        date_of_birth: '', sex: '', blood_type: '',
        height_cm: '', weight_kg: '',
        allergies: '', conditions: '', family_history: '',
    });

    useEffect(() => { loadProfile(); }, []);

    const loadProfile = async () => {
        setIsLoading(true);
        try {
            const p = await healthProfile.get();
            if (p) {
                setProfile(p);
                setForm({
                    date_of_birth: p.date_of_birth || '',
                    sex: p.sex || '',
                    blood_type: p.blood_type || '',
                    height_cm: p.height_cm?.toString() || '',
                    weight_kg: p.weight_kg?.toString() || '',
                    allergies: (p.allergies || []).join(', '),
                    conditions: (p.conditions || []).join(', '),
                    family_history: (p.family_history || []).join(', '),
                });
            }
        } catch { /* empty */ }
        setIsLoading(false);
    };

    const handleSave = async () => {
        try {
            const data = {
                date_of_birth: form.date_of_birth || null,
                sex: form.sex || null,
                blood_type: form.blood_type || null,
                height_cm: form.height_cm ? parseFloat(form.height_cm) : null,
                weight_kg: form.weight_kg ? parseFloat(form.weight_kg) : null,
                allergies: form.allergies ? form.allergies.split(',').map(s => s.trim()).filter(Boolean) : [],
                conditions: form.conditions ? form.conditions.split(',').map(s => s.trim()).filter(Boolean) : [],
                family_history: form.family_history ? form.family_history.split(',').map(s => s.trim()).filter(Boolean) : [],
            };
            const updated = await healthProfile.upsert(data);
            setProfile(updated);
            setIsEditing(false);
        } catch { /* empty */ }
    };

    if (isLoading) return <div style={{ padding: '2rem', display: 'flex', justifyContent: 'center' }}><div className="spinner" /></div>;

    return (
        <div style={{ padding: '2rem', maxWidth: '48rem', margin: '0 auto' }} className="animate-fade-in">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
                <h2 style={{ fontSize: '1.5rem', fontWeight: 700 }}>🫀 Health Profile</h2>
                <button className={`btn ${isEditing ? 'btn-secondary' : 'btn-primary'}`} onClick={() => isEditing ? handleSave() : setIsEditing(true)}>
                    {isEditing ? '💾 Save' : '✏️ Edit'}
                </button>
            </div>

            <div className="card" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                {[
                    { label: 'Date of Birth', key: 'date_of_birth', type: 'date' },
                    { label: 'Sex', key: 'sex', type: 'text' },
                    { label: 'Blood Type', key: 'blood_type', type: 'text' },
                    { label: 'Height (cm)', key: 'height_cm', type: 'number' },
                    { label: 'Weight (kg)', key: 'weight_kg', type: 'number' },
                ].map(({ label, key, type }) => (
                    <div key={key}>
                        <label style={{ fontSize: '0.75rem', fontWeight: 500, color: 'var(--color-surface-500)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>{label}</label>
                        {isEditing ? (
                            <input className="input" type={type} value={form[key as keyof typeof form]} onChange={(e) => setForm({ ...form, [key]: e.target.value })} style={{ marginTop: '0.25rem' }} />
                        ) : (
                            <p style={{ fontWeight: 500, marginTop: '0.25rem' }}>{profile?.[key as keyof HealthProfile] || '—'}</p>
                        )}
                    </div>
                ))}
            </div>

            {/* List fields */}
            {[
                { label: '⚠️ Allergies', key: 'allergies', items: profile?.allergies },
                { label: '🏥 Conditions', key: 'conditions', items: profile?.conditions },
                { label: '👨‍👩‍👧 Family History', key: 'family_history', items: profile?.family_history },
            ].map(({ label, key, items }) => (
                <div className="card" style={{ marginTop: '1rem' }} key={key}>
                    <h3 style={{ fontWeight: 600, marginBottom: '0.5rem' }}>{label}</h3>
                    {isEditing ? (
                        <input className="input" value={form[key as keyof typeof form]} onChange={(e) => setForm({ ...form, [key]: e.target.value })} placeholder="Comma-separated values" />
                    ) : (
                        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.375rem' }}>
                            {(items || []).length > 0
                                ? (items || []).map((item, i) => <span key={i} className="badge badge-warning">{item}</span>)
                                : <span style={{ color: 'var(--color-surface-400)', fontSize: '0.875rem' }}>None recorded</span>}
                        </div>
                    )}
                </div>
            ))}
        </div>
    );
}
