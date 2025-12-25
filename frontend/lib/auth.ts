// [Task]: T019
// [Spec]: specs/001-phase-ii-web-app/spec.md
// [Phase]: Hackathon II Phase II

import { setAuthToken, clearAuth, getUserId, getAuthToken, isAuthenticated } from './api';

/**
 * Better Auth configuration and helper functions
 *
 * Note: For this hackathon, we're using a simplified auth approach
 * with JWT tokens stored in localStorage. Better Auth integration
 * can be added later for production.
 */

export interface AuthUser {
  id: number;
  email: string;
  token: string;
}

export interface AuthState {
  user: AuthUser | null;
  isAuthenticated: boolean;
}

// Get current auth state
export const getAuthState = (): AuthState => {
  const token = getAuthToken();
  const userId = getUserId();
  const email = typeof window !== 'undefined' ? localStorage.getItem('user_email') : null;

  if (token && userId && email) {
    return {
      user: {
        id: userId,
        email,
        token,
      },
      isAuthenticated: true,
    };
  }

  return {
    user: null,
    isAuthenticated: false,
  };
};

// Save auth state after login/register
export const saveAuthState = (token: string, userId: number, email: string) => {
  setAuthToken(token, userId, email);
};

// Clear auth state on logout
export const logout = () => {
  clearAuth();
  if (typeof window !== 'undefined') {
    window.location.href = '/login';
  }
};

// Check if user is authenticated
export const checkAuth = (): boolean => {
  return isAuthenticated();
};

// Get current user ID
export const getCurrentUserId = (): number | null => {
  return getUserId();
};

// Require authentication (use in components/pages)
export const requireAuth = () => {
  if (typeof window !== 'undefined' && !isAuthenticated()) {
    window.location.href = '/login';
    return false;
  }
  return true;
};

export const BETTER_AUTH_SECRET = process.env.BETTER_AUTH_SECRET || '';
