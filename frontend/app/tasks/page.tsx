// [Task]: T043, T044, T045, T046
// [Spec]: specs/001-phase-ii-web-app/spec.md
// [Phase]: Hackathon II Phase II

'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { tasksAPI, getUserId } from '@/lib/api';
import { requireAuth } from '@/lib/auth';

interface Task {
  id: number;
  user_id: number;
  title: string;
  description: string | null;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

export default function TasksPage() {
  const router = useRouter();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [newTaskTitle, setNewTaskTitle] = useState('');
  const [newTaskDescription, setNewTaskDescription] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const userId = getUserId();

  // Require authentication
  useEffect(() => {
    if (!requireAuth()) {
      router.push('/login');
    } else {
      loadTasks();
    }
  }, []);

  // Load tasks (T045)
  const loadTasks = async () => {
    if (!userId) return;

    try {
      setLoading(true);
      const data = await tasksAPI.list(userId);
      setTasks(data);
    } catch (err) {
      console.error('Error loading tasks:', err);
      setError('Failed to load tasks');
    } finally {
      setLoading(false);
    }
  };

  // Create task (T044)
  const handleCreateTask = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!userId || !newTaskTitle.trim()) return;

    try {
      await tasksAPI.create(userId, newTaskTitle, newTaskDescription || undefined);
      setNewTaskTitle('');
      setNewTaskDescription('');
      await loadTasks(); // Refresh list
    } catch (err) {
      console.error('Error creating task:', err);
      setError('Failed to create task');
    }
  };

  // Toggle complete
  const handleToggleComplete = async (taskId: number) => {
    if (!userId) return;

    try {
      await tasksAPI.toggleComplete(userId, taskId);
      await loadTasks(); // Refresh list
    } catch (err) {
      console.error('Error toggling task:', err);
    }
  };

  // Delete task
  const handleDeleteTask = async (taskId: number) => {
    if (!userId) return;
    if (!confirm('Are you sure you want to delete this task?')) return;

    try {
      await tasksAPI.delete(userId, taskId);
      await loadTasks(); // Refresh list
    } catch (err) {
      console.error('Error deleting task:', err);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow">
        <div className="max-w-4xl mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold text-gray-900">My Tasks</h1>
        </div>
      </div>

      <div className="max-w-4xl mx-auto px-4 py-8">
        {/* Task Creation Form (T040) */}
        <div className="bg-white rounded-lg shadow p-6 mb-6">
          <h2 className="text-xl font-semibold mb-4">Create New Task</h2>
          <form onSubmit={handleCreateTask} className="space-y-4">
            <div>
              <input
                type="text"
                value={newTaskTitle}
                onChange={(e) => setNewTaskTitle(e.target.value)}
                placeholder="Task title (required)"
                required
                maxLength={500}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <textarea
                value={newTaskDescription}
                onChange={(e) => setNewTaskDescription(e.target.value)}
                placeholder="Description (optional)"
                maxLength={2000}
                rows={3}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <button
              type="submit"
              className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 font-medium"
            >
              Add Task
            </button>
          </form>
        </div>

        {/* Error Message */}
        {error && (
          <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg mb-4">
            {error}
          </div>
        )}

        {/* Loading State */}
        {loading && <p className="text-center text-gray-600">Loading tasks...</p>}

        {/* Empty State (T046) */}
        {!loading && tasks.length === 0 && (
          <div className="bg-white rounded-lg shadow p-12 text-center">
            <p className="text-gray-600 text-lg">No tasks yet. Create your first task above!</p>
          </div>
        )}

        {/* Task List (T042, T041) */}
        {!loading && tasks.length > 0 && (
          <div className="space-y-4">
            {tasks.map((task) => (
              <div
                key={task.id}
                className="bg-white rounded-lg shadow p-6 hover:shadow-md transition-shadow"
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center space-x-3">
                      {/* Completion Checkbox */}
                      <input
                        type="checkbox"
                        checked={task.completed}
                        onChange={() => handleToggleComplete(task.id)}
                        className="w-5 h-5 text-blue-600 rounded focus:ring-2 focus:ring-blue-500"
                      />
                      {/* Title */}
                      <h3
                        className={`text-lg font-medium ${
                          task.completed ? 'line-through text-gray-500' : 'text-gray-900'
                        }`}
                      >
                        {task.title}
                      </h3>
                      {/* Completed Badge */}
                      {task.completed && (
                        <span className="bg-green-100 text-green-800 text-xs px-2 py-1 rounded">
                          ✓ Completed
                        </span>
                      )}
                    </div>
                    {/* Description */}
                    {task.description && (
                      <p className="mt-2 text-gray-600 ml-8">{task.description}</p>
                    )}
                  </div>

                  {/* Delete Button */}
                  <button
                    onClick={() => handleDeleteTask(task.id)}
                    className="text-red-600 hover:text-red-800 font-medium ml-4"
                  >
                    Delete
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
