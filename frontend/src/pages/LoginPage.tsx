/* Login Page */
import { useState } from 'react';
import { useAuthStore } from '../stores/authStore';

export default function LoginPage() {
    const { login, signup, isLoading, error, clearError } = useAuthStore();
    const [isSignup, setIsSignup] = useState(false);
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [displayName, setDisplayName] = useState('');

    const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();
        if (isSignup) {
            await signup(email, displayName, password);
        } else {
            await login(email, password);
        }
    };

    const toggleMode = () => {
        setIsSignup(!isSignup);
        clearError();
    };

    return (
        <div style={{ minHeight: '100dvh', display: 'flex', alignItems: 'center', justifyContent: 'center', background: 'linear-gradient(135deg, var(--color-primary-50), var(--color-accent-50))' }}>
            <div className="card animate-fade-in" style={{ width: '100%', maxWidth: '24rem', padding: '2rem' }}>
                {/* Header */}
                <div style={{ textAlign: 'center', marginBottom: '2rem' }}>
                    <div style={{ fontSize: '2.5rem', marginBottom: '0.5rem' }}>🩺</div>
                    <h1 style={{ fontSize: '1.75rem', fontWeight: 700 }}>
                        <span className="text-gradient">MedAssist</span>
                    </h1>
                    <p style={{ color: 'var(--color-surface-500)', fontSize: '0.875rem', marginTop: '0.25rem' }}>
                        {isSignup ? 'Create your account' : 'Welcome back'}
                    </p>
                </div>

                {error && (
                    <div style={{ background: '#fee2e2', color: '#991b1b', padding: '0.625rem 0.875rem', borderRadius: 'var(--radius-md)', fontSize: '0.8125rem', marginBottom: '1rem' }}>
                        {error}
                    </div>
                )}

                <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '0.875rem' }}>
                    {isSignup && (
                        <div>
                            <label style={{ fontSize: '0.8125rem', fontWeight: 500, marginBottom: '0.25rem', display: 'block', color: 'var(--color-surface-600)' }}>
                                Display Name
                            </label>
                            <input
                                className="input"
                                type="text"
                                value={displayName}
                                onChange={(e) => setDisplayName(e.target.value)}
                                placeholder="Your name"
                                required
                            />
                        </div>
                    )}

                    <div>
                        <label style={{ fontSize: '0.8125rem', fontWeight: 500, marginBottom: '0.25rem', display: 'block', color: 'var(--color-surface-600)' }}>
                            Email
                        </label>
                        <input
                            className="input"
                            type="email"
                            value={email}
                            onChange={(e) => setEmail(e.target.value)}
                            placeholder="you@example.com"
                            required
                        />
                    </div>

                    <div>
                        <label style={{ fontSize: '0.8125rem', fontWeight: 500, marginBottom: '0.25rem', display: 'block', color: 'var(--color-surface-600)' }}>
                            Password
                        </label>
                        <input
                            className="input"
                            type="password"
                            value={password}
                            onChange={(e) => setPassword(e.target.value)}
                            placeholder="••••••••"
                            required
                            minLength={8}
                        />
                    </div>

                    <button
                        className="btn btn-primary btn-lg"
                        style={{ width: '100%', marginTop: '0.5rem' }}
                        type="submit"
                        disabled={isLoading}
                    >
                        {isLoading ? (
                            <span style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                                <div className="spinner" /> {isSignup ? 'Creating…' : 'Signing in…'}
                            </span>
                        ) : (
                            isSignup ? 'Create Account' : 'Sign In'
                        )}
                    </button>
                </form>

                <p style={{ textAlign: 'center', marginTop: '1.5rem', fontSize: '0.8125rem', color: 'var(--color-surface-500)' }}>
                    {isSignup ? 'Already have an account?' : "Don't have an account?"}{' '}
                    <button
                        onClick={toggleMode}
                        style={{ color: 'var(--color-primary-600)', fontWeight: 500, background: 'none', border: 'none', cursor: 'pointer', textDecoration: 'underline' }}
                    >
                        {isSignup ? 'Sign In' : 'Sign Up'}
                    </button>
                </p>
            </div>
        </div>
    );
}
