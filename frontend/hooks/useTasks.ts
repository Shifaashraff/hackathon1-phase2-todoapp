'use client';

import { useState, useEffect, useCallback } from 'react';
import { useAuth } from './useAuth';
import { getTasks, toggleTaskComplete, createTask, deleteTask } from '@/lib/api';
import type { Task } from '@/types';

interface UseTasksReturn {
  tasks: Task[];
  isLoading: boolean;
  error: string | null;
  toggleTask: (taskId: string) => Promise<void>;
  addTask: (title: string) => Promise<void>;
  removeTask: (taskId: string) => Promise<void>;
  refetch: () => Promise<void>;
  togglingId: string | null;
  deletingId: string | null;
}

export function useTasks(): UseTasksReturn {
  const { user } = useAuth();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [togglingId, setTogglingId] = useState<string | null>(null);
  const [deletingId, setDeletingId] = useState<string | null>(null);

  const fetchTasks = useCallback(async () => {
    if (!user) return;

    setIsLoading(true);
    setError(null);

    try {
      const response = await getTasks(user.id);
      setTasks(response.tasks);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
    } finally {
      setIsLoading(false);
    }
  }, [user]);

  useEffect(() => {
    fetchTasks();
  }, [fetchTasks]);

  const toggleTask = useCallback(
    async (taskId: string) => {
      if (!user || togglingId) return;

      setTogglingId(taskId);

      // Optimistic update
      setTasks((prev) =>
        prev.map((task) =>
          task.id === taskId ? { ...task, completed: !task.completed } : task
        )
      );

      try {
        const updatedTask = await toggleTaskComplete(user.id, taskId);
        setTasks((prev) =>
          prev.map((task) => (task.id === taskId ? updatedTask : task))
        );
      } catch (err) {
        // Revert on error
        setTasks((prev) =>
          prev.map((task) =>
            task.id === taskId ? { ...task, completed: !task.completed } : task
          )
        );
        setError(err instanceof Error ? err.message : 'Failed to update task');
      } finally {
        setTogglingId(null);
      }
    },
    [user, togglingId]
  );

  const addTask = useCallback(
    async (title: string) => {
      if (!user) return;

      try {
        const newTask = await createTask(user.id, title);
        setTasks((prev) => [newTask, ...prev]);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to create task');
        throw err;
      }
    },
    [user]
  );

  const removeTask = useCallback(
    async (taskId: string) => {
      if (!user || deletingId) return;

      setDeletingId(taskId);

      try {
        await deleteTask(user.id, taskId);
        setTasks((prev) => prev.filter((task) => task.id !== taskId));
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to delete task');
      } finally {
        setDeletingId(null);
      }
    },
    [user, deletingId]
  );

  return {
    tasks,
    isLoading,
    error,
    toggleTask,
    addTask,
    removeTask,
    refetch: fetchTasks,
    togglingId,
    deletingId,
  };
}
