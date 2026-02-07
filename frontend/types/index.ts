// User entity - returned from Better Auth
export interface User {
  id: string;
  email: string;
  createdAt: string;
}

// Session entity - authentication session
export interface Session {
  token: string;
  expiresAt: string;
  user: User;
}

// Task entity - user's task item
export interface Task {
  id: string;
  title: string;
  completed: boolean;
  userId: string;
  createdAt: string;
  updatedAt: string;
}

// Client-side authentication state
export interface AuthState {
  user: User | null;
  isLoading: boolean;
  isAuthenticated: boolean;
  error: string | null;
}

// Form data types
export interface SignupFormData {
  email: string;
  password: string;
}

export interface SigninFormData {
  email: string;
  password: string;
}

// API response types
export interface AuthResponse {
  user: User;
  session: Session;
}

export interface ErrorResponse {
  error: string;
  message: string;
  statusCode: number;
}

export interface TaskListResponse {
  tasks: Task[];
  total: number;
}
