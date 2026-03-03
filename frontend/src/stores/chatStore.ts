/* Chat store — Zustand */
import { create } from 'zustand';
import { conversations } from '../lib/api';
import type { Conversation, Message, AgentType } from '../types';

interface ChatState {
    conversations: Conversation[];
    activeConversation: Conversation | null;
    messages: Message[];
    isLoading: boolean;
    isSending: boolean;
    error: string | null;
    loadConversations: () => Promise<void>;
    createConversation: (title?: string, agentType?: AgentType) => Promise<Conversation>;
    selectConversation: (id: string) => Promise<void>;
    sendMessage: (content: string) => Promise<void>;
    deleteConversation: (id: string) => Promise<void>;
    clearError: () => void;
}

export const useChatStore = create<ChatState>((set, get) => ({
    conversations: [],
    activeConversation: null,
    messages: [],
    isLoading: false,
    isSending: false,
    error: null,

    loadConversations: async () => {
        set({ isLoading: true });
        try {
            const convs = await conversations.list();
            set({ conversations: convs, isLoading: false });
        } catch (e: unknown) {
            set({ error: e instanceof Error ? e.message : 'Failed to load conversations', isLoading: false });
        }
    },

    createConversation: async (title, agentType = 'copilot') => {
        const conv = await conversations.create(title, agentType);
        set((s) => ({ conversations: [conv, ...s.conversations], activeConversation: conv, messages: [] }));
        return conv;
    },

    selectConversation: async (id) => {
        set({ isLoading: true });
        try {
            const [conv, msgs] = await Promise.all([conversations.get(id), conversations.messages(id)]);
            set({ activeConversation: conv, messages: msgs, isLoading: false });
        } catch (e: unknown) {
            set({ error: e instanceof Error ? e.message : 'Failed to load conversation', isLoading: false });
        }
    },

    sendMessage: async (content) => {
        const { activeConversation } = get();
        if (!activeConversation) return;

        // Optimistic user bubble
        const userMsg: Message = {
            id: `temp-${Date.now()}`,
            conversation_id: activeConversation.id,
            role: 'user',
            content,
            sources: [],
            created_at: new Date().toISOString(),
        };
        set((s) => ({ messages: [...s.messages, userMsg], isSending: true }));

        try {
            const assistantMsg = await conversations.chat(activeConversation.id, content);
            set((s) => ({
                messages: [...s.messages.filter((m) => m.id !== userMsg.id), userMsg, assistantMsg],
                isSending: false,
            }));
        } catch (e: unknown) {
            set({ error: e instanceof Error ? e.message : 'Failed to send message', isSending: false });
        }
    },

    deleteConversation: async (id) => {
        await conversations.delete(id);
        const { activeConversation } = get();
        set((s) => ({
            conversations: s.conversations.filter((c) => c.id !== id),
            activeConversation: activeConversation?.id === id ? null : activeConversation,
            messages: activeConversation?.id === id ? [] : s.messages,
        }));
    },

    clearError: () => set({ error: null }),
}));
