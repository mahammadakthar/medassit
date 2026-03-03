/* Error Boundary component */
import { Component, type ErrorInfo, type ReactNode } from 'react';

interface Props {
    children: ReactNode;
}

interface State {
    hasError: boolean;
    error: Error | null;
}

export default class ErrorBoundary extends Component<Props, State> {
    constructor(props: Props) {
        super(props);
        this.state = { hasError: false, error: null };
    }

    static getDerivedStateFromError(error: Error): State {
        return { hasError: true, error };
    }

    componentDidCatch(error: Error, errorInfo: ErrorInfo) {
        console.error('ErrorBoundary caught:', error, errorInfo);
    }

    render() {
        if (this.state.hasError) {
            return (
                <div style={{
                    minHeight: '100dvh',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    flexDirection: 'column',
                    gap: '1rem',
                    padding: '2rem',
                    background: 'var(--color-surface-50)',
                }}>
                    <div style={{ fontSize: '3rem' }}>⚠️</div>
                    <h1 style={{ fontSize: '1.5rem', fontWeight: 700, color: 'var(--color-surface-900)' }}>
                        Something went wrong
                    </h1>
                    <p style={{ color: 'var(--color-surface-500)', maxWidth: '24rem', textAlign: 'center' }}>
                        An unexpected error occurred. Please try refreshing the page.
                    </p>
                    <div style={{ display: 'flex', gap: '0.75rem', marginTop: '0.5rem' }}>
                        <button
                            className="btn btn-primary"
                            onClick={() => window.location.reload()}
                        >
                            Refresh Page
                        </button>
                        <button
                            className="btn btn-secondary"
                            onClick={() => this.setState({ hasError: false, error: null })}
                        >
                            Try Again
                        </button>
                    </div>
                    {this.state.error && (
                        <details style={{ marginTop: '1rem', fontSize: '0.75rem', color: 'var(--color-surface-400)', maxWidth: '32rem' }}>
                            <summary style={{ cursor: 'pointer' }}>Error details</summary>
                            <pre style={{ whiteSpace: 'pre-wrap', marginTop: '0.5rem', padding: '0.75rem', background: 'var(--color-surface-100)', borderRadius: 'var(--radius-md)' }}>
                                {this.state.error.message}
                            </pre>
                        </details>
                    )}
                </div>
            );
        }

        return this.props.children;
    }
}
