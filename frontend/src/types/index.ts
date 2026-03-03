/* MedAssist TypeScript type definitions */

export interface User {
    id: string;
    email: string;
    display_name: string;
    created_at: string;
}

export interface TokenResponse {
    access_token: string;
    refresh_token: string;
    token_type: string;
}

export interface AuthResponse {
    user: User;
    tokens: TokenResponse;
}

export interface HealthProfile {
    id: string;
    user_id: string;
    date_of_birth: string | null;
    sex: string | null;
    blood_type: string | null;
    height_cm: number | null;
    weight_kg: number | null;
    allergies: string[];
    conditions: string[];
    family_history: string[];
}

export interface Medication {
    id: string;
    user_id: string;
    name: string;
    dosage: string | null;
    frequency: string | null;
    prescribing_reason: string | null;
    start_date: string | null;
    end_date: string | null;
    is_active: boolean;
    generic_alternatives: Record<string, unknown>[];
    interactions: Record<string, unknown>[];
}

export interface Appointment {
    id: string;
    user_id: string;
    doctor_name: string;
    specialty: string | null;
    facility: string | null;
    appointment_date: string;
    reason: string | null;
    status: string;
    pre_visit_brief: string | null;
    post_visit_notes: string | null;
}

export interface Conversation {
    id: string;
    user_id: string;
    title: string | null;
    agent_type: string;
    created_at: string;
}

export interface Message {
    id: string;
    conversation_id: string;
    role: 'user' | 'assistant';
    content: string;
    sources: Source[];
    created_at: string;
}

export interface Source {
    index: number;
    content: string;
    metadata: Record<string, unknown>;
}

export interface DiagnosisGap {
    id: string;
    user_id: string;
    gap_type: string;
    title: string;
    description: string | null;
    severity: 'critical' | 'high' | 'medium' | 'low';
    evidence: Record<string, unknown>[];
    recommended_action: string | null;
    status: string;
}

export interface Screening {
    id: string;
    user_id: string;
    screening_name: string;
    recommended_frequency: string | null;
    last_completed: string | null;
    next_due: string | null;
    guideline_source: string | null;
    status: string;
}

export type AgentType = 'copilot' | 'drug_optimization' | 'pre_visit' | 'gap_detector' | 'appointment_copilot';
