/* Appointments Page */
import { useState, useEffect } from 'react';
import { appointments } from '../lib/api';
import type { Appointment } from '../types';

const STATUS_COLORS: Record<string, string> = {
    scheduled: 'badge-primary',
    completed: 'badge-success',
    cancelled: 'badge-danger',
    missed: 'badge-warning',
};

export default function AppointmentsPage() {
    const [appts, setAppts] = useState<Appointment[]>([]);
    const [isLoading, setIsLoading] = useState(true);
    const [showForm, setShowForm] = useState(false);
    const [form, setForm] = useState({ doctor_name: '', specialty: '', facility: '', appointment_date: '', reason: '' });

    useEffect(() => { loadAppts(); }, []);

    const loadAppts = async () => {
        setIsLoading(true);
        try { setAppts(await appointments.list()); } catch { /* empty */ }
        setIsLoading(false);
    };

    const handleAdd = async () => {
        try {
            await appointments.create(form);
            setForm({ doctor_name: '', specialty: '', facility: '', appointment_date: '', reason: '' });
            setShowForm(false);
            loadAppts();
        } catch { /* empty */ }
    };

    const handleDelete = async (id: string) => {
        try { await appointments.delete(id); loadAppts(); } catch { /* empty */ }
    };

    const formatDate = (d: string) => {
        try { return new Date(d).toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' }); }
        catch { return d; }
    };

    return (
        <div style={{ padding: '2rem', maxWidth: '56rem', margin: '0 auto' }} className="animate-fade-in">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
                <h2 style={{ fontSize: '1.5rem', fontWeight: 700 }}>📅 Appointments</h2>
                <button className="btn btn-primary" onClick={() => setShowForm(!showForm)}>+ Schedule</button>
            </div>

            {showForm && (
                <div className="card animate-slide-up" style={{ marginBottom: '1rem' }}>
                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '0.75rem' }}>
                        <input className="input" placeholder="Doctor name *" value={form.doctor_name} onChange={(e) => setForm({ ...form, doctor_name: e.target.value })} />
                        <input className="input" placeholder="Specialty" value={form.specialty} onChange={(e) => setForm({ ...form, specialty: e.target.value })} />
                        <input className="input" placeholder="Facility" value={form.facility} onChange={(e) => setForm({ ...form, facility: e.target.value })} />
                        <input className="input" type="datetime-local" value={form.appointment_date} onChange={(e) => setForm({ ...form, appointment_date: e.target.value })} />
                        <input className="input" placeholder="Reason for visit" value={form.reason} onChange={(e) => setForm({ ...form, reason: e.target.value })} style={{ gridColumn: '1 / -1' }} />
                    </div>
                    <div style={{ display: 'flex', gap: '0.5rem', marginTop: '0.75rem', justifyContent: 'flex-end' }}>
                        <button className="btn btn-secondary" onClick={() => setShowForm(false)}>Cancel</button>
                        <button className="btn btn-primary" onClick={handleAdd} disabled={!form.doctor_name || !form.appointment_date}>Save</button>
                    </div>
                </div>
            )}

            {isLoading ? (
                <div style={{ display: 'flex', justifyContent: 'center', padding: '2rem' }}><div className="spinner" /></div>
            ) : appts.length === 0 ? (
                <div className="card" style={{ textAlign: 'center', padding: '3rem', color: 'var(--color-surface-400)' }}>
                    <p style={{ fontSize: '2rem', marginBottom: '0.5rem' }}>📅</p>
                    <p>No appointments scheduled. Click "+ Schedule" to add one.</p>
                </div>
            ) : (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                    {appts.map((appt) => (
                        <div key={appt.id} className="card" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                            <div>
                                <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                                    <h3 style={{ fontWeight: 600 }}>Dr. {appt.doctor_name}</h3>
                                    <span className={`badge ${STATUS_COLORS[appt.status] || 'badge-info'}`}>{appt.status}</span>
                                </div>
                                <p style={{ fontSize: '0.8125rem', color: 'var(--color-surface-500)', marginTop: '0.25rem' }}>
                                    {[appt.specialty, appt.facility].filter(Boolean).join(' · ')}
                                </p>
                                <p style={{ fontSize: '0.8125rem', marginTop: '0.375rem' }}>
                                    📅 {formatDate(appt.appointment_date)}
                                    {appt.reason && <> · {appt.reason}</>}
                                </p>
                            </div>
                            <button className="btn btn-ghost btn-sm" onClick={() => handleDelete(appt.id)} style={{ color: 'var(--color-danger)' }}>🗑️</button>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
