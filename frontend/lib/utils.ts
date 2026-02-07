import { type ClassValue, clsx } from 'clsx';

// Utility for conditionally joining classNames
export function cn(...inputs: ClassValue[]): string {
  return inputs.filter(Boolean).join(' ');
}

// Format date for display
export function formatDate(dateString: string): string {
  return new Date(dateString).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  });
}

// Check if token is expired
export function isTokenExpired(expiresAt: string): boolean {
  return new Date(expiresAt) <= new Date();
}

// Get error message from API response
export function getErrorMessage(error: unknown): string {
  if (error instanceof Error) {
    return error.message;
  }
  if (typeof error === 'string') {
    return error;
  }
  return 'An unexpected error occurred';
}

// Delay utility for loading states
export function delay(ms: number): Promise<void> {
  return new Promise(resolve => setTimeout(resolve, ms));
}
