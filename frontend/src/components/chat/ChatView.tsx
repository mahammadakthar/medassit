/* Chat view component */
import { useState, useRef, useEffect } from 'react';
import { useChatStore } from '../../stores/chatStore';

export default function ChatView() {
    const { activeConversation, messages, isSending, sendMessage } = useChatStore();
    const [input, setInput] = useState('');
    const messagesEndRef = useRef<HTMLDivElement>(null);

    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages]);

    const handleSend = async () => {
        const text = input.trim();
        if (!text || isSending) return;
        setInput('');
        await sendMessage(text);
    };

    const handleKeyDown = (e: React.KeyboardEvent) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSend();
        }
    };

    if (!activeConversation) {
        return (
            <div style={{ display: 'flex', flex: 1, alignItems: 'center', justifyContent: 'center', flexDirection: 'column', gap: '1rem', color: 'var(--color-surface-400)' }}>
                <div style={{ fontSize: '3rem' }}>🩺</div>
                <h2 style={{ fontSize: '1.5rem', fontWeight: 600 }} className="text-gradient">Welcome to MedAssist</h2>
                <p style={{ maxWidth: '28rem', textAlign: 'center', lineHeight: 1.6 }}>
                    Start a conversation with your AI health co-pilot. Ask about medications, prepare for appointments, or get health insights.
                </p>
            </div>
        );
    }

    return (
        <div style={{ display: 'flex', flexDirection: 'column', height: '100%' }}>
            {/* Messages area */}
            <div style={{ flex: 1, overflowY: 'auto', padding: '1.5rem', display: 'flex', flexDirection: 'column', gap: '1rem' }} className="scrollbar-hide">
                {messages.map((msg) => (
                    <div key={msg.id} style={{ display: 'flex', justifyContent: msg.role === 'user' ? 'flex-end' : 'flex-start' }} className="animate-fade-in">
                        <div className={`chat-bubble chat-bubble-${msg.role === 'user' ? 'user' : 'assistant'}`}>
                            <div style={{ whiteSpace: 'pre-wrap' }}>{msg.content}</div>
                            {msg.sources && msg.sources.length > 0 && (
                                <div style={{ marginTop: '0.5rem', paddingTop: '0.5rem', borderTop: '1px solid rgba(0,0,0,0.1)', fontSize: '0.75rem', color: 'var(--color-surface-500)' }}>
                                    📚 {msg.sources.length} source{msg.sources.length > 1 ? 's' : ''} referenced
                                </div>
                            )}
                        </div>
                    </div>
                ))}
                {isSending && (
                    <div style={{ display: 'flex', justifyContent: 'flex-start' }} className="animate-fade-in">
                        <div className="chat-bubble chat-bubble-assistant" style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                            <div className="spinner" /> Thinking...
                        </div>
                    </div>
                )}
                <div ref={messagesEndRef} />
            </div>

            {/* Input area */}
            <div style={{ padding: '1rem 1.5rem', borderTop: '1px solid var(--color-surface-200)', background: 'white' }}>
                <div style={{ display: 'flex', gap: '0.75rem', alignItems: 'flex-end' }}>
                    <textarea
                        className="input"
                        value={input}
                        onChange={(e) => setInput(e.target.value)}
                        onKeyDown={handleKeyDown}
                        placeholder="Ask MedAssist anything..."
                        rows={1}
                        style={{ resize: 'none', minHeight: '2.75rem', maxHeight: '8rem' }}
                    />
                    <button
                        className="btn btn-primary"
                        onClick={handleSend}
                        disabled={!input.trim() || isSending}
                    >
                        Send
                    </button>
                </div>
                <p style={{ fontSize: '0.6875rem', color: 'var(--color-surface-400)', marginTop: '0.375rem', textAlign: 'center' }}>
                    ⚕️ Not a substitute for professional medical advice
                </p>
            </div>
        </div>
    );
}
