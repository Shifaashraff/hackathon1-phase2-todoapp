import { Metadata } from 'next';
import { TaskList } from '@/components/tasks/TaskList';

export const metadata: Metadata = {
  title: 'Tasks - Todo App',
  description: 'View and manage your tasks',
};

export default function TasksPage() {
  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900 sm:text-3xl">
            Your Tasks
          </h1>
          <p className="mt-1 text-gray-600">
            Manage and track your tasks
          </p>
        </div>
      </div>

      {/* Task List */}
      <TaskList />
    </div>
  );
}
