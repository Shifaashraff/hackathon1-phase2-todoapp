'use client';

import { getToken, clearAuth } from './auth';
import type { Task, TaskListResponse } from '@/types';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Custom error for API failures
export class ApiError extends Error {
  constructor(
    message: string,
    public statusCode: number,
    public errorCode?: string
  ) {
    super(message);
    this.name = 'ApiError';
  }
}

// Fetch wrapper with JWT attachment
export async function fetchWithAuth(
  endpoint: string,
  options: RequestInit = {}
): Promise<Response> {
  const token = getToken();

  const headers = new Headers(options.headers);
  headers.set('Content-Type', 'application/json');

  if (token) {
    headers.set('Authorization', `Bearer ${token}`);
  }

  const response = await fetch(`${API_URL}${endpoint}`, {
    ...options,
    headers,
  });

  // Handle 401 - session expired
  if (response.status === 401) {
    clearAuth();
    if (typeof window !== 'undefined') {
      window.location.href = '/signin?expired=true';
    }
    throw new ApiError('Session expired', 401, 'UNAUTHORIZED');
  }

  return response;
}

// Get user's tasks
export async function getTasks(userId: string): Promise<TaskListResponse> {
  const response = await fetchWithAuth(`/api/${userId}/tasks`);

  if (!response.ok) {
    const error = await response.json();
    throw new ApiError(
      error.message || 'Failed to fetch tasks',
      response.status,
      error.error
    );
  }

  return response.json();
}

// Toggle task completion
export async function toggleTaskComplete(
  userId: string,
  taskId: string
): Promise<Task> {
  const response = await fetchWithAuth(
    `/api/${userId}/tasks/${taskId}/complete`,
    { method: 'PATCH' }
  );

  if (!response.ok) {
    const error = await response.json();
    throw new ApiError(
      error.message || 'Failed to update task',
      response.status,
      error.error
    );
  }

  return response.json();
}

// Create a new task
export async function createTask(
  userId: string,
  title: string
): Promise<Task> {
  const response = await fetchWithAuth(`/api/${userId}/tasks`, {
    method: 'POST',
    body: JSON.stringify({ title }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new ApiError(
      error.message || 'Failed to create task',
      response.status,
      error.error
    );
  }

  return response.json();
}

// Delete a task
export async function deleteTask(userId: string, taskId: string): Promise<void> {
  const response = await fetchWithAuth(`/api/${userId}/tasks/${taskId}`, {
    method: 'DELETE',
  });

  if (!response.ok) {
    const error = await response.json();
    throw new ApiError(
      error.message || 'Failed to delete task',
      response.status,
      error.error
    );
  }
}
