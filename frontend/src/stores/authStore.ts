/* Auth store — Zustand */
import { create } from 'zustand';
import { auth } from '../lib/api';
import type { User } from '../types';

interface AuthState {
    user: User | null;
    isAuthenticated: boolean;
    isLoading: boolean;
    error: string | null;
    login: (email: string, password: string) => Promise<void>;
    signup: (email: string, displayName: string, password: string) => Promise<void>;
    logout: () => void;
    loadUser: () => Promise<void>;
    clearError: () => void;
}

export const useAuthStore = create<AuthState>((set) => ({
    user: null,
    isAuthenticated: !!localStorage.getItem('access_token'),
    isLoading: false,
    error: null,

    login: async (email, password) => {
        set({ isLoading: true, error: null });
        try {
            const res = await auth.login(email, password);
            set({ user: res.user, isAuthenticated: true, isLoading: false });
        } catch (e: unknown) {
            const msg = e instanceof Error ? e.message : 'Login failed';
            set({ error: msg, isLoading: false });
        }
    },

    signup: async (email, displayName, password) => {
        set({ isLoading: true, error: null });
        try {
            const res = await auth.signup(email, displayName, password);
            set({ user: res.user, isAuthenticated: true, isLoading: false });
        } catch (e: unknown) {
            const msg = e instanceof Error ? e.message : 'Signup failed';
            set({ error: msg, isLoading: false });
        }
    },

    logout: () => {
        auth.logout();
        set({ user: null, isAuthenticated: false });
    },

    loadUser: async () => {
        if (!localStorage.getItem('access_token')) return;
        set({ isLoading: true });
        try {
            const user = await auth.me();
            set({ user, isAuthenticated: true, isLoading: false });
        } catch {
            auth.logout();
            set({ user: null, isAuthenticated: false, isLoading: false });
        }
    },

    clearError: () => set({ error: null }),
}));
