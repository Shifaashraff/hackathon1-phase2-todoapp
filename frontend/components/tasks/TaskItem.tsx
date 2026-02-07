'use client';

import type { Task } from '@/types';
import { formatDate } from '@/lib/utils';

interface TaskItemProps {
  task: Task;
  onToggle: (taskId: string) => Promise<void>;
  onDelete: (taskId: string) => Promise<void>;
  isToggling?: boolean;
  isDeleting?: boolean;
}

export function TaskItem({
  task,
  onToggle,
  onDelete,
  isToggling = false,
  isDeleting = false
}: TaskItemProps) {
  const handleToggle = async () => {
    if (!isToggling && !isDeleting) {
      await onToggle(task.id);
    }
  };

  const handleDelete = async () => {
    if (!isToggling && !isDeleting) {
      await onDelete(task.id);
    }
  };

  const isDisabled = isToggling || isDeleting;

  return (
    <div
      className={`
        flex items-center gap-4 p-4 bg-white rounded-lg border border-gray-200
        transition-opacity ${isDisabled ? 'opacity-50' : ''}
      `}
    >
      {/* Checkbox */}
      <button
        type="button"
        onClick={handleToggle}
        disabled={isDisabled}
        className={`
          flex-shrink-0 w-6 h-6 rounded-full border-2
          flex items-center justify-center
          min-h-touch min-w-touch
          transition-colors
          ${
            task.completed
              ? 'bg-primary-600 border-primary-600'
              : 'border-gray-300 hover:border-primary-400'
          }
        `}
        aria-label={task.completed ? 'Mark as incomplete' : 'Mark as complete'}
      >
        {task.completed && (
          <svg
            className="w-4 h-4 text-white"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M5 13l4 4L19 7"
            />
          </svg>
        )}
      </button>

      {/* Task Content */}
      <div className="flex-1 min-w-0">
        <p
          className={`
            text-sm font-medium
            ${task.completed ? 'text-gray-400 line-through' : 'text-gray-900'}
          `}
        >
          {task.title}
        </p>
        <p className="text-xs text-gray-500 mt-1">
          Created {formatDate(task.createdAt)}
        </p>
      </div>

      {/* Delete Button */}
      <button
        type="button"
        onClick={handleDelete}
        disabled={isDisabled}
        className="flex-shrink-0 p-2 text-gray-400 hover:text-red-600 transition-colors disabled:opacity-50"
        aria-label="Delete task"
      >
        {isDeleting ? (
          <svg className="w-5 h-5 animate-spin" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path>
          </svg>
        ) : (
          <svg
            className="w-5 h-5"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
            />
          </svg>
        )}
      </button>
    </div>
  );
}
